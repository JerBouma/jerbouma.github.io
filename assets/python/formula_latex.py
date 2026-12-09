"""Strict LaTeX rendering of Finance Toolkit formula lines.

Every bullet under "The formula is as follows:" in the Finance Toolkit docstrings
follows one small grammar (ASCII only, one relation per line, name(t-k) lags,
_x and _{i,t} subscripts, a fixed list of functions, sum(i=1..N, expr) and
prod(...), an optional leading "where " and trailing " if condition").
to_latex(line) parses a line with that grammar and returns the LaTeX body of
its display math, or None when the line does not follow the grammar, so the
caller can fall back to its own heuristics.

The tokenizer, the grammar check (check_formula_line) and the parser below are
a copy of the grammar module that the Finance Toolkit docstrings are checked
against; the renderer mirrors that parser and builds LaTeX instead.
"""

import re

# ── The grammar (copied from the Finance Toolkit formula grammar) ─────────────

FUNCTIONS = {
    "sum", "prod", "max", "min", "ln", "log", "exp", "sqrt", "abs", "sign",
    "floor", "ceil", "sin", "cos", "tan", "arctan", "mean", "var", "std",
    "cov", "corr", "E", "P", "argmax", "argmin", "hat", "bar", "tilde",
}
GREEK = {
    "alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta", "iota",
    "kappa", "lambda", "mu", "nu", "xi", "pi", "rho", "sigma", "tau", "upsilon",
    "phi", "chi", "psi", "omega", "ell",
    "Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi", "Sigma", "Upsilon", "Phi", "Psi", "Omega",
}
RELATIONS = ("<=", ">=", "!=", "=", "<", ">")
# small words allowed inside a name between two capitalised words (EV to EBITDA, Return on Equity)
CONNECTORS = {"to", "of", "on", "per", "in", "and", "from", "for", "the", "at", "by", "over"}

_TOKEN = re.compile(r"""
    (?P<space>\s+)
  | (?P<number>\d+(?:\.\d+)?(?:e-?\d+)?)
  | (?P<code>`[A-Za-z_][A-Za-z0-9_]*`)
  | (?P<word>[A-Z][a-z][A-Za-z0-9]*(?:-[A-Z][A-Za-z0-9]*)+|[A-Z]{2,}[0-9]*(?:-[A-Z]{2,}[A-Za-z0-9]*)+|[A-Z]-[A-Z][a-z][A-Za-z0-9]*|[A-Za-z][A-Za-z0-9]*)
  | (?P<range>\.\.)
  | (?P<rel><=|>=|!=|=|<|>)
  | (?P<op>[-+*/^(),'_{}])
""", re.VERBOSE)
_LAG = re.compile(r"\(t(?:[+-](?:\d+|[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)?))?\)")


_HINTS = {
    ":": "a label with ':' is not part of the grammar: write Name = expression",
    "|": "|x| is not part of the grammar: write abs(x)",
    "[": "square brackets are not part of the grammar: use ( ) or a subscript _{...}",
    "%": "'%' is not part of the grammar: write the fraction (0.05)",
    ";": "one equation per line: split at the ';' into separate bullets",
}


class _Fail(Exception):
    pass


def _tokenize(text):
    tokens, pos = [], 0
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m:
            raise _Fail(_HINTS.get(text[pos], f"character {text[pos]!r} is not part of the grammar"))
        kind = m.lastgroup
        if kind != "space":
            # remember whether a space came right before, for "f(" vs "f ("
            tokens.append((kind, m.group(), pos, pos > 0 and text[pos - 1] == " "))
        pos = m.end()
    return tokens


class _Parser:
    def __init__(self, text):
        self.text = text
        self.toks = _tokenize(text)
        self.i = 0
        self.problems = []

    def peek(self, k=0):
        j = self.i + k
        return self.toks[j] if j < len(self.toks) else (None, None, len(self.text), False)

    def take(self, value=None):
        tok = self.peek()
        if tok[0] is None:
            raise _Fail("the line ends too early")
        if value is not None and tok[1] != value:
            raise _Fail(f"expected {value!r} at {self.text[tok[2]:tok[2] + 12]!r}")
        self.i += 1
        return tok

    def expr(self):
        if self.peek()[1] in ("+", "-"):
            self.take()
        self.term()
        while self.peek()[1] in ("+", "-"):
            self.take()
            self.term()

    def term(self):
        self.power()
        while self.peek()[1] in ("*", "/"):
            self.take()
            self.power()

    def power(self):
        self.unary()
        if self.peek()[1] == "^":
            self.take()
            self.unary()

    def unary(self):
        if self.peek()[1] in ("+", "-"):
            self.take()
            self.unary()
        else:
            self.primary()

    def primary(self):
        kind, value, pos, _ = self.peek()
        if kind in ("number", "code"):
            self.take()
        elif value == "(":
            self.take()
            self.expr()
            self.take(")")
        elif kind == "word":
            self.atom()
        elif kind is None:
            raise _Fail("the line ends too early")
        else:
            raise _Fail(f"unexpected {value!r} at {self.text[pos:pos + 12]!r}")

    def word(self):
        _, w, pos, _ = self.take()
        if re.fullmatch(r"[A-Za-z]+\d+", w) and w not in FUNCTIONS:
            suggestion = re.sub(r"(\d+)$", r"_\1", w)
            self.problems.append(f"{w!r}: write the subscript with an underscore ({suggestion})")
        elif w in GREEK or w in FUNCTIONS or len(w) == 1 or w[0].isupper():
            pass
        elif w == "if":
            raise _Fail("'if' can only appear once, after the equation")
        else:
            self.problems.append(f"{w!r} is prose: move it to the Notes")
        return w

    def args(self):
        self.expr()
        while self.peek()[1] == ",":
            self.take()
            self.expr()

    def atom(self):
        first = self.word()
        words = [first]
        # a run of words is one name (Gross Profit, Dominant Cycle Period)
        while self.peek()[0] == "word" and self.peek()[3]:
            nxt, after = self.peek(), self.peek(1)
            if nxt[1] in CONNECTORS and after[0] == "word" and after[3] and after[1][0].isupper():
                self.take()
                words.append(nxt[1])
                continue
            words.append(self.word())
        if self.peek()[1] == "_":
            self.subscript()
        nxt = self.peek()
        if nxt[1] == "(" and not nxt[3]:
            rest = self.text[nxt[2]:]
            lag = _LAG.match(rest.replace(" ", "")) if rest.startswith("(t") else None
            if lag and rest.startswith(lag.group()):
                end = nxt[2] + len(lag.group())
                while self.peek()[2] < end:
                    self.take()
            elif len(words) == 1 and first in ("sum", "prod") and self._has_range():
                self.take("(")
                self.take()  # the index
                self.take("=")
                self.expr()
                self.take("..")
                self.expr()
                self.take(",")
                self.expr()
                self.take(")")
            else:
                if len(words) == 1 and first[0].islower() and first not in FUNCTIONS and first not in GREEK and len(first) > 1:
                    self.problems.append(f"{first}(...) is not a known function: use one of the list or name it in a 'where' line")
                self.take("(")
                self.args()
                self.take(")")
        elif nxt[1] == "(" and len(words) == 1 and first in FUNCTIONS:
            self.problems.append(f"no space between {first!r} and '('")
        if self.peek()[1] == "'":
            self.take()

    def _has_range(self):
        depth, j = 0, self.i
        while j < len(self.toks):
            v = self.toks[j][1]
            depth += v == "("
            depth -= v == ")"
            if v == ".." and depth == 1:
                return True
            if depth == 0 and j > self.i:
                return False
            j += 1
        return False

    def subscript(self):
        self.take("_")
        if self.peek()[1] == "{":
            self.take()
            while self.peek()[1] not in ("}", None):
                kind, value, pos, _ = self.take()
                if kind not in ("word", "number") and value not in (",", "+", "-"):
                    raise _Fail(f"{value!r} inside a subscript")
            self.take("}")
        elif self.peek()[0] in ("word", "number") and not self.peek()[3]:
            self.take()
        else:
            raise _Fail("'_' must be followed by the subscript")

    def relation_side(self, what):
        self.expr()
        kind, value, pos, _ = self.peek()
        if kind != "rel":
            raise _Fail(f"{what} needs a relation (=, <, >, <=, >=, !=)" if kind is None
                        else f"unexpected {value!r} at {self.text[pos:pos + 12]!r}")
        self.take()
        self.expr()


def _split_top_level(text, sep):
    depth = 0
    for m in re.finditer(re.escape(sep), text):
        depth = text[:m.start()].count("(") - text[:m.start()].count(")")
        if depth == 0:
            return text[:m.start()], text[m.end():]
    return text, None


def check_formula_line(line: str) -> list[str]:
    """The reasons a formula line breaks the grammar; empty when it passes."""
    text = line.strip()
    if text.startswith("- "):
        text = text[2:].strip()
    text = text.rstrip(".").rstrip()
    if not text:
        return ["empty formula line"]
    bad = sorted({c for c in text if ord(c) > 127})
    if bad:
        return [f"non-ASCII characters {''.join(bad)!r}: write Greek as names (sigma), sums as sum(i=1..N, x), powers as ^2, subscripts as _t"]
    if text.startswith("where "):
        text = text[6:]
    equation, condition = _split_top_level(text, " if ")
    problems = []
    for part, what in ((equation, "the equation"), (condition, "the condition")):
        if part is None:
            continue
        try:
            parser = _Parser(part)
        except _Fail as exc:
            problems.append(str(exc))
            continue
        try:
            parser.relation_side(what)
            kind, value, pos, _ = parser.peek()
            if kind == "rel":
                raise _Fail("one relation per line: no chains such as a = b = c")
            if value == ",":
                raise _Fail("one equation per line: split at the comma into separate bullets")
            if kind == "word":
                raise _Fail(f"{part[pos:]!r} is prose: move it to the Notes, or put each equation in its own bullet")
            if kind is not None:
                raise _Fail(f"unexpected {value!r} at {part[pos:pos + 12]!r}")
        except _Fail as exc:
            parser.problems.append(str(exc))
        problems += parser.problems
    return list(dict.fromkeys(problems))


# ── The renderer ──────────────────────────────────────────────────────────────

_REL_TEX = {"=": "=", "<": "<", ">": ">", "<=": r"\leq", ">=": r"\geq", "!=": r"\neq"}
# functions written as an operator name followed by brackets
_OPERATORS = {"ln": r"\ln", "log": r"\log", "exp": r"\exp", "sin": r"\sin", "cos": r"\cos",
              "tan": r"\tan", "max": r"\max", "min": r"\min",
              "argmax": r"\operatorname*{arg\,max}", "argmin": r"\operatorname*{arg\,min}",
              "mean": r"\operatorname{mean}", "var": r"\operatorname{var}", "std": r"\operatorname{std}",
              "cov": r"\operatorname{cov}", "corr": r"\operatorname{corr}", "sign": r"\operatorname{sign}",
              "arctan": r"\arctan"}
_TALL = re.compile(r"\\frac|\\sum|\\prod|\\sqrt|\^|\\left|\\widehat|\\overline")


class _Node:
    """A rendered piece of a formula and what kind of piece it is.

    kind: "num", "code", "atom", "call", "group" (a bracketed expression, inner
    is the expression without brackets), "neg", "pow", "prod", "frac", "big"
    (a sum or product operator with its body) or "add" (terms joined by + / -).
    An atom also keeps its base (the name) and rest (subscript, prime, brackets)
    so hat() and bar() can put the accent on the name only.
    """

    __slots__ = ("tex", "kind", "inner", "base", "rest", "single")

    def __init__(self, tex, kind, inner=None, base=None, rest="", single=False):
        self.tex, self.kind, self.inner = tex, kind, inner
        self.base, self.rest, self.single = base, rest, single


def _paren(tex: str) -> str:
    return r"\left(" + tex + r"\right)" if _TALL.search(tex) else "(" + tex + ")"


def _unwrap(node: _Node) -> str:
    """An operand's LaTeX without the brackets of a bracketed group."""
    return node.inner.tex if node.kind == "group" else node.tex


def _symbol(word: str) -> tuple[str, bool]:
    """A single word as LaTeX, and whether it is a one-character symbol."""
    if word == "Infinity":
        return r"\infty", True
    if word in GREEK:
        return "\\" + word, True
    if len(word) == 1:
        return word, True
    if word in FUNCTIONS:
        return _OPERATORS.get(word, r"\operatorname{" + word + "}"), False
    return r"\text{" + word + "}", False


_SUPERSCRIPT_WORDS = {"star": "*", "plus": "+", "minus": "-"}


def _finish(tex: str) -> str:
    """S_star, x_plus and x_minus are written S*, x+ and x-: the word becomes a superscript."""
    for word, mark in _SUPERSCRIPT_WORDS.items():
        tex = tex.replace(r"_{\text{" + word + "}}", "^{" + mark + "}")
    return tex


def _sub_word(word: str) -> str:
    """A word inside a subscript: symbols stay math, longer words are text."""
    if word.isdigit() or re.fullmatch(r"\d+(\.\d+)?", word):
        return word
    if word in GREEK:
        return "\\" + word
    if len(word) == 1:
        return word
    return r"\text{" + word + "}"


def _name(words: list[str]) -> tuple[str, bool]:
    """A run of words as one name: Gross Profit -> \\text{Gross Profit}."""
    if len(words) == 1:
        return _symbol(words[0])
    if all(w in GREEK or len(w) == 1 for w in words):  # Delta t, Delta P
        return " ".join(_symbol(w)[0] for w in words), False
    if words[0] in ("ln", "log", "exp") and len(words) == 2:
        return _OPERATORS[words[0]] + " " + _symbol(words[1])[0], False
    pieces, text = [], []
    for k, w in enumerate(words):
        # Delta Cash is a change and sigma a symbol, but Omega Ratio and Gamma Exposure are names
        if w in GREEK and (w.islower() or (w == "Delta" and k == 0 and words[1] not in GREEK)):
            if text:
                pieces.append(r"\text{" + " ".join(text) + " }")
                text = []
            pieces.append("\\" + w)
        else:
            text.append(w)
    if text:
        pieces.append(r"\text{" + " ".join(text) + "}")
    return "".join(pieces), False  # Delta Cash -> \Delta\text{Cash}


def _lag(text: str) -> str:
    """(t-1) -> t-1, (t+h) -> t+h, (t-n_s) -> t-n_{s}."""
    def ident(m):
        parts = m.group(0).split("_", 1)
        tex = _sub_word(parts[0])
        return tex + ("_{" + _sub_word(parts[1]) + "}" if len(parts) == 2 else "")
    return re.sub(r"[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)?", ident, text[1:-1])


class _Renderer(_Parser):
    """The grammar's parser, building LaTeX on the way."""

    def __init__(self, text):
        super().__init__(text)
        self.inline_frac = 0  # inside an exponent, a / b stays a slash

    def expr(self):
        sign = self.take()[1] if self.peek()[1] in ("+", "-") else ""
        node = self.term()
        tex = sign + node.tex
        more = False
        while self.peek()[1] in ("+", "-"):
            tex += " " + self.take()[1] + " " + self.term().tex
            more = True
        if more:
            return _Node(tex, "add")
        return _Node(tex, "neg") if sign else node

    def _product(self, factors):
        if len(factors) == 1:
            return factors[0]
        return _Node(r" \cdot ".join(f.tex for f in factors), "prod")

    def term(self):
        factors = [self.power()]
        while self.peek()[1] in ("*", "/"):
            op = self.take()[1]
            right = self.power()
            if op == "*":
                factors.append(right)
                continue
            num = self._product(factors)
            # in an exponent or a lag a short fraction stays a slash: x^{1/10}, t-n/2
            if self.inline_frac and r"\text" not in num.tex + right.tex:
                factors = [_Node(num.tex + "/" + right.tex, "prod")]
            else:
                factors = [_Node(r"\frac{" + _unwrap(num) + "}{" + _unwrap(right) + "}", "frac")]
        return self._product(factors)

    def power(self):
        base = self.unary()
        if self.peek()[1] != "^":
            return base
        self.take()
        self.inline_frac += 1
        exponent = self.unary()
        self.inline_frac -= 1
        tex = base.tex
        if base.kind == "pow":
            tex = "{" + tex + "}"
        return _Node(tex + "^{" + _unwrap(exponent) + "}", "pow")

    def unary(self):
        if self.peek()[1] in ("+", "-"):
            sign = self.take()[1]
            node = self.unary()
            return _Node(sign + node.tex, "neg")
        return self.primary()

    def primary(self):
        kind, value, pos, _ = self.peek()
        if kind == "number":
            self.take()
            return _Node(value, "num")
        if kind == "code":
            self.take()
            return _Node(r"\texttt{" + value.strip("`").replace("_", r"\_") + "}", "code")
        if value == "(":
            self.take()
            inner = self.expr()
            self.take(")")
            return _Node(_paren(inner.tex), "group", inner=inner)
        if kind == "word":
            return self.atom()
        if kind is None:
            raise _Fail("the line ends too early")
        raise _Fail(f"unexpected {value!r} at {self.text[pos:pos + 12]!r}")

    def args(self):
        nodes = [self.expr()]
        while self.peek()[1] == ",":
            self.take()
            nodes.append(self.expr())
        return nodes

    def subscript(self):
        """The subscript's pieces, as a list of LaTeX strings joined later."""
        self.take("_")
        pieces = []
        start = self.i
        if self.peek()[1] == "{":
            self.take()
            while self.peek()[1] not in ("}", None):
                kind, value, pos, _ = self.take()
                if kind not in ("word", "number") and value not in (",", "+", "-"):
                    raise _Fail(f"{value!r} inside a subscript")
                pieces.append(_sub_word(value) if kind in ("word", "number") else value)
            self.take("}")
        elif self.peek()[0] in ("word", "number") and not self.peek()[3]:
            pieces.append(_sub_word(self.take()[1]))
            # NOPAT_T+1 and B_t-1 written without spaces are one subscript
            while (self.peek()[1] in ("+", "-") and not self.peek()[3]
                   and self.peek(1)[0] in ("word", "number") and not self.peek(1)[3]):
                pieces.append(self.take()[1])
                pieces.append(_sub_word(self.take()[1]))
        else:
            raise _Fail("'_' must be followed by the subscript")
        self.raw_sub = "".join(t[1] for t in self.toks[start:self.i])
        return "".join(pieces)

    def atom(self):
        first = self.word()
        words = [first]
        while self.peek()[0] == "word" and self.peek()[3]:
            nxt, after = self.peek(), self.peek(1)
            if nxt[1] in CONNECTORS and after[0] == "word" and after[3] and after[1][0].isupper():
                self.take()
                words.append(nxt[1])
                continue
            words.append(self.word())
        sub = self.subscript() if self.peek()[1] == "_" else ""
        lag, call, big = "", None, None
        nxt = self.peek()
        if nxt[1] == "(" and not nxt[3]:
            rest = self.text[nxt[2]:]
            match = _LAG.match(rest.replace(" ", "")) if rest.startswith("(t") else None
            # sqrt(t) and exp(t) are calls; a lag is on a name (P(t-1) is a price)
            if len(words) == 1 and first in FUNCTIONS and len(first) > 1:
                match = None
            if match and rest.startswith(match.group()):
                end = nxt[2] + len(match.group())
                while self.peek()[2] < end:
                    self.take()
                lag = _lag(match.group())
            elif len(words) == 1 and first in ("sum", "prod") and self._has_range():
                self.take("(")
                index = _sub_word(self.take()[1])
                self.take("=")
                lower = self.expr()
                self.take("..")
                upper = self.expr()
                self.take(",")
                body = self.expr()
                self.take(")")
                big = (index, lower, upper, body)
            else:
                # Close(t - `window`) and I(t - 12), written with spaces, are lags too
                spaced_lag = (self.peek(1)[1] == "t" and self.peek(2)[1] in ("+", "-")
                              and not (len(words) == 1 and first in FUNCTIONS))
                self.take("(")
                self.inline_frac += spaced_lag
                call = self.args()
                self.inline_frac -= spaced_lag
                self.take(")")
                if spaced_lag and len(call) == 1:
                    lag = call[0].tex.replace(" - ", "-").replace(" + ", "+")
                    call = None
        prime = ""
        if self.peek()[1] == "'":
            self.take()
            prime = "'"

        if big:
            index, lower, upper, body = big
            op = r"\sum" if first == "sum" else r"\prod"
            body_tex = _paren(body.tex) if body.kind == "add" else body.tex
            tex = op + "_{" + index + "=" + lower.tex + "}^{" + upper.tex + "} " + body_tex
            return _Node(tex, "big")

        if call is not None and len(words) == 1 and first in FUNCTIONS and not lag:
            return self._function(first, sub, call, prime)

        if call is None and not lag and sub and len(words) == 1 and first in FUNCTIONS and len(first) > 1:
            # a lowercase argument name written without backticks (sum_window)
            tex = r"\texttt{" + (first + "_" + self.raw_sub).replace("_", r"\_") + "}"
            return _Node(tex + prime, "code")
        base, single = _name(words)
        script = ",".join(p for p in (sub, lag) if p)
        rest = prime + ("_{" + script + "}" if script else "")
        if call is not None:
            rest += _paren(", ".join(a.tex for a in call))
        return _Node(base + rest, "call" if call is not None else "atom", base=base, rest=rest, single=single)

    def _function(self, name, sub, args, prime):
        joined = ", ".join(a.tex for a in args)
        sub_tex = "_{" + sub + "}" if sub else ""
        if name == "sqrt":
            tex = r"\sqrt{" + joined + "}"
        elif name == "abs":
            # \lvert, not |: a bare pipe can make kramdown read the line as a table
            tex = r"\left\lvert " + joined + r"\right\rvert"
        elif name == "floor":
            tex = r"\left\lfloor " + joined + r"\right\rfloor"
        elif name == "ceil":
            tex = r"\left\lceil " + joined + r"\right\rceil"
        elif name == "E":
            tex = r"\mathbb{E}" + sub_tex + r"\left[" + joined + r"\right]"
            sub_tex = ""
        elif name == "P":
            # in the docstrings P(...) is a price or discount factor far more often than a probability
            tex = "P" + sub_tex + _paren(joined)
            sub_tex = ""
        elif name in ("hat", "bar", "tilde") and len(args) == 1:
            arg = args[0]
            narrow, wide = {"hat": (r"\hat", r"\widehat"), "bar": (r"\bar", r"\overline"),
                            "tilde": (r"\tilde", r"\widetilde")}[name]
            if arg.kind == "atom" and arg.base is not None:
                accent = narrow if arg.single else wide
                tex = accent + "{" + arg.base + "}" + arg.rest
            else:
                tex = wide + "{" + _unwrap(arg) + "}"
        elif name in ("sum", "prod"):
            op = r"\sum" if name == "sum" else r"\prod"
            tex = op + sub_tex + " " + (joined if len(args) == 1 and args[0].kind in ("atom", "num", "pow", "call")
                                        else r"\left(" + joined + r"\right)")
            sub_tex = ""
        else:
            tex = _OPERATORS.get(name, r"\operatorname{" + name + "}") + sub_tex + r"\left(" + joined + r"\right)"
            sub_tex = ""
        if sub_tex:
            tex += sub_tex
        return _Node(tex + prime, "call")

    def relation(self):
        left = self.expr()
        kind, value, pos, _ = self.peek()
        if kind != "rel":
            raise _Fail("no relation")
        self.take()
        right = self.expr()
        if self.peek()[0] is not None:
            raise _Fail("trailing tokens")
        return left.tex + " " + _REL_TEX[value] + " " + right.tex

    def expression(self):
        """A relation, or a bare expression such as hat(Omega) or sqrt(252)."""
        left = self.expr()
        kind, value, _, _ = self.peek()
        if kind == "rel":
            self.take()
            right = self.expr()
            if self.peek()[0] is not None:
                raise _Fail("trailing tokens")
            return left.tex + " " + _REL_TEX[value] + " " + right.tex
        if kind is not None:
            raise _Fail("trailing tokens")
        return left.tex


def expression_to_latex(text: str) -> str | None:
    """The LaTeX of maths marked in prose ($$...$$): a relation or a bare expression,
    or None when it doesn't parse."""
    try:
        return _finish(_Renderer(text.strip()).expression())
    except (_Fail, IndexError, ValueError):
        return None


def to_latex(line: str) -> str | None:
    """The LaTeX body (without $$) of a formula line, or None when it breaks the grammar."""
    if check_formula_line(line):
        return None
    text = line.strip()
    if text.startswith("- "):
        text = text[2:].strip()
    text = text.rstrip(".").rstrip()
    prefix = ""
    if text.startswith("where "):
        text = text[6:]
        prefix = r"\text{where}\;\; "
    equation, condition = _split_top_level(text, " if ")
    try:
        latex = prefix + _Renderer(equation).relation()
        if condition is not None:
            latex += r" \quad \text{if } " + _Renderer(condition).relation()
    except _Fail:
        return None
    return _finish(latex)
