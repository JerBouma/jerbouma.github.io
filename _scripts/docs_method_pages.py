"""Give every named method of a Finance Toolkit function a page of its own.

A docstring that describes several methods does so in blocks (the layout agreed
with the Finance Toolkit): a paragraph opening "The <Name> is/are ...", then a
lead-in starting "The formula for the <Name>" with its formulas, then how to read
it. _plugins/docs_metric_pages.rb turns each block into a page; this script
writes what that needs, for every function with blocks:

- an entry per method in _data/docs_variants.yml (argument and block name), the
  method found by matching the block's name with the options of `method` in the
  docstring's Args ("Gaussian VaR" is "gaussian", "Price Bands" is "price_bands"),
- a sidebar entry per method right under the function's own in
  _data/navigation.yml, named after the block.

The first block whose method is the default stays on the function's own page.
Existing entries are left as they are, so names can be edited by hand. Run it
after regenerating the docs, then _scripts/docs_variant_outputs.py for the
example output of each new page and _scripts/financetoolkit_docs_charts.py
<module>.<function> for its chart (every method page has one):

    python _scripts/docs_method_pages.py [module[.function] ...]
"""

import re
import sys
from pathlib import Path

DOCS = Path("_pages/financetoolkit/documentation")
VARIANTS = Path("_data/docs_variants.yml")
NAV = Path("_data/navigation.yml")
SECTION = re.compile(r"^## (\w+)\n(.*?)(?=^## \w+\n|\Z)", re.M | re.S)


def blocks(description: str) -> list[str]:
    """The method names of a description's blocks, in order (as the plugin finds them)."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", description)]
    names = []
    for i, para in enumerate(paras):
        rest = re.match(r"The formula for the (.+)\Z", para, re.S)
        if not rest:
            continue
        words = rest.group(1).split()
        for k in range(len(words), 0, -1):
            cand = re.sub(r"[,:;.]\Z", "", " ".join(words[:k]))
            # a name ends in a capitalised word ("Kernel VaR", not "Kernel VaR is")
            if not re.search(r"[A-Z0-9]", cand.split()[-1]):  # "t-Test" counts
                continue
            if any(re.match(re.escape(f"The {cand}") + r"(?![\w-])", p) for p in paras[:i]):
                names.append(cand)
                break
    return names if len(names) >= 2 else []


PARAMETERS = ("method", "risk_measure", "model")


def choice(body: str, names: list[str]) -> tuple[str, list[tuple[str, str]], str | None]:
    """The argument that picks the method (method, or risk_measure and model where the
    choice is made there): the one whose option labels name the most blocks."""
    best = ("method", [], None)
    best_hits = -1
    for parameter in PARAMETERS:
        opts, default = options(body, parameter)
        hits = sum(1 for _, label in opts if label_name(label) in names)
        if opts and hits > best_hits:
            best, best_hits = (parameter, opts, default), hits
    return best


def options(body: str, parameter: str = "method") -> tuple[list[tuple[str, str]], str | None]:
    """The options of an argument as (code, label), and the default."""
    m = re.search(rf"<u>{parameter} \(str[^)]*\):</u>(.*?)(?=\n- <u>|\n\*\*Returns|\Z)", body, re.S)
    if not m:
        return [], None
    text = re.sub(r"\s+", " ", m.group(1))
    found = re.findall(r'"([a-z0-9_-]+)"(?: \(([^()]*(?:\([^()]*\)[^()]*)*)\)|: ([^"]*))?', text)
    default = re.search(r'Defaults to "([a-z0-9_-]+)"', text)
    return [(code, label or alt) for code, label, alt in found], default.group(1) if default else None


def norm(text: str) -> list[str]:
    return [w for w in re.split(r"[^a-z0-9]+", text.lower().replace("-", "")) if w]


def phrase(text: str) -> str:
    """A label or name for comparing: lower case, no "the", no possessive author."""
    text = re.sub(r"\b[A-Z][\w-]*'s\b", "", text or "")
    return " ".join(w for w in norm(text) if w != "the")


def label_name(label: str) -> str:
    """The block an option names: its label up to the first comma (the agreed layout,
    "Normalized Average True Range, a decimal of the close")."""
    return re.split(r",", label or "", maxsplit=1)[0].strip()


def score(name: str, code: str, label: str) -> int:
    """How well an option fits a block: its label names the block, its code words are in the name."""
    if label and label_name(label) == name:
        return 1000
    points = 0
    if label and phrase(label) == phrase(name):
        points += 100
    elif label and f" {phrase(name)} " in f" {phrase(label)} ":
        points += 80
    words = norm(name)
    parts = [p for p in re.split(r"[_-]", code) if p]
    if all(any(w.startswith(p) or (p.startswith(w) and len(w) >= 4) for w in words) for p in parts):
        points += 50 + 5 * len(parts)
    return points


def assign(names: list[str], opts: list[tuple[str, str]], default: str | None) -> dict[str, str]:
    """Each block's option: best fits first, every option once; the default takes the first
    block left over, and a last block left over takes the last option left over."""
    labels = {}
    for code, label in opts:
        labels.setdefault(code, label)
        if label and not labels[code]:
            labels[code] = label
    # ties go to the earlier block, then the earlier option ("book" before "market", both Asset Liquidity)
    pairs = sorted(((score(n, c, l), -i, -j, n, c) for i, n in enumerate(names) for j, (c, l) in enumerate(labels.items())), reverse=True)
    found: dict[str, str] = {}
    for points, _, _, name, code in pairs:
        if points and name not in found and code not in found.values():
            found[name] = code
    left = [n for n in names if n not in found]
    if left and default and default not in found.values():
        found[left.pop(0)] = default
    rest = [c for c in labels if c not in found.values()]
    if len(left) == 1 and len(rest) == 1:
        found[left[0]] = rest[0]
    return found


def main(modules: list[str]) -> None:
    variants = VARIANTS.read_text()
    nav = NAV.read_text()
    for page in sorted(DOCS.glob("*.md")):
        module = page.stem
        if modules and not any(m == module or m.startswith(module + ".") for m in modules):
            continue
        for fn, body in SECTION.findall(page.read_text()):
            if modules and module not in modules and f"{module}.{fn}" not in modules:
                continue
            description = re.split(r"\*\*Args:\*\*|```python", body)[0]
            names = blocks(description)
            if not names:
                continue
            parameter, opts, default = choice(body, names)
            main_entry = re.search(r"\n( +)- title: \"?[^\n]*\"?\n +url: +/projects/financetoolkit/docs/" + module + "#" + fn.lower() + r"\n", nav)
            if not main_entry:
                print(f"{module}.{fn}: not in the sidebar, skipped")
                continue
            added = []
            codes = assign(names, opts, default)
            for name in names:
                code = codes.get(name)
                if code is None:
                    print(f"{module}.{fn}: no option for the block {name!r}")
                    continue
                if code == default:
                    continue
                anchor = f"{fn.lower()}--{code.replace('_', '-')}"
                if f"#{anchor}\n" in nav:
                    # a block renamed in the docstring renames its entry and sidebar title
                    entry = re.search(rf"(\n  {re.escape(anchor)}:\n(?:    .*\n|\n)*?    block: )(.+)\n", variants)
                    if not entry:
                        # an older entry that cut its text with match: the block takes over
                        variants = re.sub(rf"(\n  {re.escape(anchor)}:\n)", lambda m: f"{m.group(1)}    block: {name}\n", variants, count=1)
                        print(f"{module}.{fn}: {anchor} now uses the block {name}")
                    elif entry.group(2).strip() != name:
                        variants = variants.replace(entry.group(0), f"{entry.group(1)}{name}\n", 1)
                        nav = re.sub(rf'- title: "?[^"\n]+"?(\n\s+url: +/projects/financetoolkit/docs/{module}#{re.escape(anchor)}\n)',
                                     lambda m: f'- title: "{name}"{m.group(1)}', nav, count=1)
                        print(f"{module}.{fn}: renamed {entry.group(2).strip()} to {name}")
                    continue
                added.append((anchor, f'{parameter}="{code}"', name))
            if not added:
                continue
            indent = main_entry.group(1)
            lines = "".join(
                f'{indent}- title: "{name}"\n{indent}  url: /projects/financetoolkit/docs/{module}#{anchor}\n'
                for anchor, _, name in added
            )
            at = main_entry.end()
            nav = nav[:at] + lines + nav[at:]
            entries = "".join(
                f"  {anchor}:\n    argument: '{argument}'\n    block: {name}\n" for anchor, argument, name in added
            )
            if re.search(rf"^{module}:\n", variants, re.M):
                variants = re.sub(rf"^{module}:\n", lambda m: m.group(0) + entries, variants, count=1, flags=re.M)
            else:
                variants = variants.rstrip("\n") + f"\n\n{module}:\n" + entries
            print(f"{module}.{fn}: " + ", ".join(f"{name} ({argument})" for _, argument, name in added))
    VARIANTS.write_text(variants)
    NAV.write_text(nav)


if __name__ == "__main__":
    main(sys.argv[1:])
