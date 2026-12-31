"""Draws the banner of the modelling guide (_includes/mi-banner.html).

The share-picking model of the guide as three layers, with the agent beside it. The question
changes the data of company B, and what follows from it is amber on every layer:
B sells a division, profit 30 to 20 and debt 150 to 75, so its score goes from 30 - 30 = 0
to 20 - 15 = 5. Run from the root of the repository: python3 _scripts/modelling_banner.py
"""

W, H = 300, 150  # a layer before it is tilted
FIRMS = {"A": (12, 100, 40), "B": (20, 100, 75), "C": (5, 100, 10)}
OLD_B = (30, 100, 150)

LABELS = {
    "data": ("The data", "Statements of each company"),
    "calc": ("The calculation", "The same rule every time"),
    "result": ("The result", "A ranking you can act on"),
}


def parts(profit, equity, debt):
    """Return on equity and the charge for debt, both in percent."""
    return round(100 * profit / equity), round(100 * 0.2 * debt / equity)


SCORES = {name: parts(*firm)[0] - parts(*firm)[1] for name, firm in FIRMS.items()}
RANKED = sorted(SCORES, key=SCORES.get, reverse=True)
assert SCORES == {"A": 4, "B": 5, "C": 3} and RANKED[0] == "B"


def text(x, y, words, cls="", size=17, end=False):
    anchor = ' text-anchor="end"' if end else ""
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}"{anchor}>{words}</text>'


def data():
    columns = (134, 184, 282)
    out = text(20, 28, "Company", "t-soft", 13)
    out += "".join(text(x, 28, n, "t-soft", 13, True) for x, n in zip(columns, ("Profit", "Equity", "Debt")))
    for row, (name, firm) in enumerate(FIRMS.items()):
        y = 62 + row * 35
        out += f'<path class="b-rule" d="M16 {y - 23}H284"/>' + text(20, y, name, "t-bold", 18)
        for x, now, was in zip(columns, firm, OLD_B if name == "B" else firm):
            words = str(now) if now == was else f'<tspan class="t-was">{was} &rarr;</tspan> <tspan class="t-new">{now}</tspan>'
            out += text(x, y, words, "t-num", 17, True)
    return out


def calc():
    (roe0, debt0), (roe1, debt1) = parts(*OLD_B), parts(*FIRMS["B"])
    return (text(20, 34, "Score = return on equity", "t-bold", 16)
            + text(68, 60, "&minus; 0.2 &times; debt to equity", "t-bold", 16)
            + '<path class="b-rule" d="M16 76H284"/>'
            + text(20, 104, f"B before: {roe0} &minus; {debt0} = {roe0 - debt0}", "t-soft")
            + text(20, 133, f"B after: {roe1} &minus; {debt1} = {roe1 - debt1}", "t-new", 18))


def result():
    out = ""
    for row, name in enumerate(RANKED):
        y, width = 15 + row * 43, SCORES[name] * 36
        out += (text(20, y + 23, name, "t-bold", 19)
                + f'<rect class="{"b-new" if name == "B" else "b-bar"}" x="50" y="{y}" width="{width}" height="31" rx="7"/>'
                + text(60 + width, y + 23, SCORES[name], "t-new" if name == "B" else "t-bold", 19))
    return out


CONTENT = {"data": data, "calc": calc, "result": result}


def place(tilt, x, y):
    a, b, c, d, e, f = tilt
    return a * x + c * y + e, b * x + d * y + f


def layer(kind, tilt, depth=9):
    a, b, c, d, e, f = tilt
    matrix = lambda down: f"matrix({a:.3f} {b:.3f} {c:.3f} {d:.3f} {e:.1f} {f + down:.1f})"
    card = f'width="{W}" height="{H}" rx="16"'
    out = f'<g class="b-layer k-{kind}"><rect class="b-shadow" {card} transform="{matrix(depth + 13)}"/>'
    out += "".join(f'<rect class="b-side" {card} transform="{matrix(i)}"/>' for i in range(depth, 0, -1))
    return out + f'<g transform="{matrix(0)}"><rect class="b-base" {card}/><rect class="b-face" {card}/>{CONTENT[kind]()}</g></g>'


def bubble(cls, x, y, width, lines, size, step):
    height = len(lines) * step + 16
    return (f'<rect class="{cls}" x="{x}" y="{y}" width="{width}" height="{height}" rx="12"/>'
            + "".join(text(x + 14, y + 7 + step * (i + 1) - step * 0.22, line, f"{cls}-t", size) for i, line in enumerate(lines)))


def wide():
    height, tilts = 298, {k: (.78, -.19, .60, .31, 330 + i * 22, 229 - i * 81) for i, k in enumerate(CONTENT)}
    lines, layers, labels = "", "", ""
    for kind, tilt in tilts.items():
        layers += layer(kind, tilt)
        x, y = place(tilt, 0, 26)
        lines += f'<path class="b-link" d="M270 160C306 160 {x - 44:.0f} {y:.0f} {x - 2:.0f} {y:.0f}"/><circle class="b-new" cx="{x - 1:.0f}" cy="{y:.0f}" r="4.5"/>'
        x, y = place(tilt, W, H * .5)
        labels += (f'<g class="k-{kind}"><path class="b-lead" d="M{x + 5:.0f} {y:.0f}H740"/>'
                   + text(752, f"{y + 1:.0f}", LABELS[kind][0], "t-label", 18) + text(752, f"{y + 22:.0f}", LABELS[kind][1], "t-soft", 14.5) + "</g>")
    agent = (text(24, 30, "The agent", "t-agent", 18) + text(24, 51, "Changes the data, reruns the model", "t-soft", 14.5)
             + '<rect class="b-card" x="24" y="64" width="246" height="195" rx="16"/>'
             + bubble("b-ask", 44, 76, 214, ("B sells a division and", "halves its debt. Does", "our ranking change?"), 15.5, 21)
             + bubble("b-say", 36, 166, 214, ("Yes, B goes from last to", "first. It earns less, but", "far less debt weighs on it."), 15, 21))
    return f'  <svg class="mi-banner__wide" viewBox="0 0 1000 {height}" aria-hidden="true">{layers}{lines}{agent}{labels}</svg>\n'


def small():
    top, tilts = 262, {}
    order = list(CONTENT)
    for i, kind in enumerate(order):
        tilts[kind] = (.76, -.19, .60, .36, 34, top + 20 + (len(order) - 1 - i) * 106)
    height, layers, links = 570, "", ""
    for kind, tilt in tilts.items():
        layers += layer(kind, tilt, 8)
        x, y = place(tilt, 0, 24)
        layers += f'<g class="k-{kind}">' + text(22, f"{tilt[5] - 31:.0f}", LABELS[kind][0], "t-label", 14.5) + "</g>"
        links += f'<path class="b-link" d="M10 {y - 12:.0f}Q10 {y:.0f} 22 {y:.0f}H{x - 2:.0f}"/><circle class="b-new" cx="{x:.0f}" cy="{y:.0f}" r="4"/>'
        if kind == "data":
            lowest = y
    links = f'<path class="b-link" d="M10 210V{lowest - 12:.0f}"/>' + links
    agent = (text(4, 18, "The agent", "t-agent", 17) + text(4, 38, "Changes the data, reruns the model", "t-soft", 14)
             + '<rect class="b-card" x="1.5" y="50" width="357" height="160" rx="16"/>'
             + bubble("b-ask", 44, 64, 302, ("B sells a division and halves its debt.", "Does our ranking change?"), 15.5, 22)
             + bubble("b-say", 14, 134, 302, ("Yes, B goes from last to first. It earns", "less, but far less debt weighs on it."), 15.5, 22))
    return f'  <svg class="mi-banner__small" viewBox="0 0 360 {height}" aria-hidden="true">{links}{layers}{agent}</svg>\n'


NOTE = ("{%- comment -%} The banner of the guide: the share-picking model as layers with the agent beside it. "
        "Drawn by _scripts/modelling_banner.py, change it there. {%- endcomment -%}\n")
ALT = ("Drawing: a share-picking model as three layers, the data, the calculation and the result, with an agent beside it. "
       "Asked whether the ranking changes when company B sells a division and halves its debt, the agent changes the data and "
       "reruns the model. The score of B goes from 0 to 5 and B moves from last to first.")
with open("_includes/mi-banner.html", "w", encoding="utf-8") as file:
    file.write(f'{NOTE}<figure class="mi-banner" role="img" aria-label="{ALT}">\n{wide()}{small()}</figure>\n')
