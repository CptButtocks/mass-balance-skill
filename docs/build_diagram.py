"""Draw docs/how-it-works.svg. Run: python docs/build_diagram.py"""

from pathlib import Path

W, H = 1200, 430
INK, MUTED, LINE = "#1f2933", "#5a6472", "#9aa5b1"
BLUE, GREEN, ORANGE = "#2f6db5", "#3a8a5f", "#c2571a"
FILL = {"in": "#eef3fa", "claude": "#fdf1e9", "script": "#edf6f0", "out": "#f4f5f7"}

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
     f'font-family="Segoe UI, Helvetica, Arial, sans-serif">',
     '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#ffffff"/>']


def box(x, y, w, h, kind, title, lines):
    stroke = {"in": BLUE, "claude": ORANGE, "script": GREEN, "out": MUTED}[kind]
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{FILL[kind]}" '
             f'stroke="{stroke}" stroke-width="1.5"/>')
    o.append(f'<text x="{x + 14}" y="{y + 26}" font-size="15" font-weight="600" fill="{INK}">{title}</text>')
    for i, ln in enumerate(lines):
        o.append(f'<text x="{x + 14}" y="{y + 50 + i * 19}" font-size="12.5" fill="{MUTED}">{ln}</text>')


def arrow(x1, y1, x2, y2):
    o.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{LINE}" stroke-width="1.8" fill="none" marker-end="url(#a)"/>')


box(30, 40, 230, 118, "in", "Your P&amp;ID or PFD (PDF)", ["vector or scanned", "or an existing knowledge graph", "or a short topology file"])
box(30, 186, 230, 118, "in", "Your historian export", ["CSV, Excel or Parquet", "long or wide, compressed is fine", "plus the tag list and units"])
box(310, 40, 250, 118, "claude", "1. Knowledge graph", ["bundled pid-to-kg skill:", "Claude reads the drawing,", "scripts build and check the graph"])
box(310, 186, 250, 118, "claude", "2. Balance model", ["streams, meters, utilities, vessels", "densities, accuracies, geometry", "from the process description"])
box(610, 170, 260, 150, "script", "3. Balance and reconcile", ["every stream to kg/h", "level changes as inventory", "total and component balances",
                                                           "reconciliation, GLR tests", "trailing reference, drift"])
box(920, 170, 250, 150, "out", "4. Report", ["closure vs meter accuracy", "volume vs mass", "incidents: meter error or",
                                           "real loss, when and how big", "calibration priorities"])
arrow(260, 99, 306, 99)
arrow(435, 158, 435, 182)
arrow(260, 245, 306, 245)
arrow(560, 245, 606, 245)
arrow(870, 245, 916, 245)
legend = [(ORANGE, "Claude does the reading and the judgement"), (GREEN, "tested scripts do the arithmetic"),
          (BLUE, "your inputs")]
for i, (c, t) in enumerate(legend):
    x = 30 + i * 330
    o.append(f'<rect x="{x}" y="372" width="16" height="16" rx="3" fill="{FILL[{ORANGE: "claude", GREEN: "script", BLUE: "in"}[c]]}" stroke="{c}"/>')
    o.append(f'<text x="{x + 24}" y="385" font-size="13" fill="{MUTED}">{t}</text>')
o.append("</svg>")
Path(__file__).with_name("how-it-works.svg").write_text("\n".join(o), encoding="utf-8")
print("wrote how-it-works.svg")
