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
            if not re.match(r"[^a-z]", cand.split()[-1]):
                continue
            if any(re.match(re.escape(f"The {cand}") + r"(?![\w-])", p) for p in paras[:i]):
                names.append(cand)
                break
    return names if len(names) >= 2 else []


def options(body: str) -> tuple[list[tuple[str, str]], str | None]:
    """The options of `method` as (code, label), and the default."""
    m = re.search(r"<u>method \(str[^)]*\):</u>(.*?)(?=\n- <u>|\n\*\*Returns|\Z)", body, re.S)
    if not m:
        return [], None
    text = re.sub(r"\s+", " ", m.group(1))
    found = re.findall(r'"([a-z0-9_-]+)"(?: \(([^()]*(?:\([^()]*\)[^()]*)*)\)|: ([^"]*))?', text)
    default = re.search(r'Defaults to "([a-z0-9_-]+)"', text)
    return [(code, label or alt) for code, label, alt in found], default.group(1) if default else None


def norm(text: str) -> list[str]:
    return [w for w in re.split(r"[^a-z0-9]+", text.lower().replace("-", "")) if w]


def match(name: str, opts: list[tuple[str, str]]) -> str | None:
    """The option whose code words all start a word of the block's name (studentt: Student-T)."""
    words = norm(name)
    best = None
    for code, label in opts:
        parts = [p for p in re.split(r"[_-]", code) if p]
        if all(any(w.startswith(p) or p.startswith(w) and len(w) >= 4 for w in words) for p in parts):
            if best is None or len(code) > len(best):
                best = code
    if best:
        return best
    # else the label: every word of the name but the function's own word (VaR) in it
    for code, label in opts:
        if label and all(w in norm(label) for w in words[:-1] or words):
            return code
    return None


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
            opts, default = options(body)
            main_entry = re.search(r"\n( +)- title: \"?[^\n]*\"?\n +url: /projects/financetoolkit/docs/" + module + "#" + fn.lower() + r"\n", nav)
            if not main_entry:
                print(f"{module}.{fn}: not in the sidebar, skipped")
                continue
            added = []
            for name in names:
                code = match(name, opts)
                if code is None:
                    print(f"{module}.{fn}: no option for the block {name!r}")
                    continue
                if code == default:
                    continue
                anchor = f"{fn.lower()}--{code.replace('_', '-')}"
                if f"#{anchor}\n" in nav:
                    continue
                added.append((anchor, code, name))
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
                f"  {anchor}:\n    argument: 'method=\"{code}\"'\n    block: {name}\n" for anchor, code, name in added
            )
            if re.search(rf"^{module}:\n", variants, re.M):
                variants = re.sub(rf"^{module}:\n", lambda m: m.group(0) + entries, variants, count=1, flags=re.M)
            else:
                variants = variants.rstrip("\n") + f"\n\n{module}:\n" + entries
            print(f"{module}.{fn}: " + ", ".join(f"{name} ({code})" for _, code, name in added))
    VARIANTS.write_text(variants)
    NAV.write_text(nav)


if __name__ == "__main__":
    main(sys.argv[1:])
