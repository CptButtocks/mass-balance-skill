"""Charts and the written report (Markdown and a self-contained HTML page)."""

from __future__ import annotations

import base64
import html
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

__all__ = ["write_report"]

INK = "#1f2933"
MUTED = "#6b7785"
GRID = "#e4e7eb"
C1 = "#2f6db5"
C2 = "#c2571a"
C3 = "#3a8a5f"
SHADE = "#f3d9cc"


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def _shade(ax, incidents):
    for inc in incidents:
        ax.axvspan(pd.Timestamp(inc["start"]), pd.Timestamp(inc["end"]), color=SHADE, lw=0, zorder=0)


def _charts(run, out: Path) -> list[tuple[str, str]]:
    s = run["summary"]
    R = run["R"]
    det = run["det"]
    incidents = s["incidents"]
    charts = []

    # 1. daily closure of each balance, as % of inflow
    cl = {c["constraint"]: c for c in s["baseline_closure"]}
    bal = [c for c in R.columns if cl[c]["inflow"]]
    if bal:
        fig, axes = plt.subplots(len(bal), 1, figsize=(10, 2.4 * len(bal)), sharex=True, squeeze=False)
        for ax, c in zip(axes[:, 0], bal):
            d = R[c].resample("1D").mean() / cl[c]["inflow"] * 100
            unc = 2 * cl[c]["stated_uncertainty_1sigma"] / cl[c]["inflow"] * 100
            _shade(ax, incidents)
            ax.axhspan(-unc, unc, color=GRID, lw=0, zorder=0.5)
            ax.axhline(0, color=MUTED, lw=0.8)
            ax.plot(d.index, d.values, color=C1, lw=1.6, marker="o", ms=2.5)
            ax.set_ylabel("% of in", color=MUTED, fontsize=9)
            ax.set_title(f"{c}: in minus out minus accumulation (daily)", loc="left", fontsize=10, color=INK)
            _style(ax)
        axes[-1, 0].text(0, -0.35, "Grey band: plus or minus twice the uncertainty from stated meter accuracy. "
                                   "Shaded: incidents.", transform=axes[-1, 0].transAxes, fontsize=8, color=MUTED)
        fig.tight_layout()
        f = out / "chart_closure.png"
        fig.savefig(f, dpi=130)
        plt.close(fig)
        charts.append(("Balance closure", f.name))

    # 2. detection statistic
    fig, ax = plt.subplots(figsize=(10, 2.8))
    _shade(ax, incidents)
    g = det["global"].clip(lower=1e-2)
    ax.semilogy(g.index, g.values, color=C1, lw=1.2)
    ax.axhline(det.attrs.get("threshold", s["detection"]["threshold"]), color=C2, lw=1, ls="--")
    ax.set_title("Change from baseline in all balances together (chi-square, rolling "
                 f"{s['detection']['window']})", loc="left", fontsize=10, color=INK)
    ax.text(1.0, 1.02, "dashed: alarm threshold", transform=ax.transAxes, ha="right", fontsize=8, color=C2)
    _style(ax)
    fig.tight_layout()
    f = out / "chart_detection.png"
    fig.savefig(f, dpi=130)
    plt.close(fig)
    charts.append(("Detection", f.name))

    # 3. volume vs mass in the baseline
    vc = s["volume_vs_mass"]
    if vc:
        fig, ax = plt.subplots(figsize=(6, 2.6))
        labels, vals, cols = [], [], []
        for v in vc:
            labels += [f"{v['envelope']}\nby volume", f"{v['envelope']}\nby mass"]
            vals += [v["volume_gap_pct"], v["mass_gap_pct"]]
            cols += [C2, C1]
        ax.barh(labels, vals, color=cols)
        ax.axvline(0, color=MUTED, lw=0.8)
        for i, v in enumerate(vals):
            ax.text(v, i, f" {v:+.2f} %", va="center", ha="left" if v >= 0 else "right", fontsize=9, color=INK)
        ax.set_title("Baseline gap, in minus out, % of in", loc="left", fontsize=10, color=INK)
        _style(ax)
        ax.grid(axis="x", color=GRID)
        lo, hi = min(vals + [0]), max(vals + [0])
        pad = 0.35 * (hi - lo or 1)
        ax.set_xlim(lo - pad, hi + pad)
        fig.tight_layout()
        f = out / "chart_volume_vs_mass.png"
        fig.savefig(f, dpi=130)
        plt.close(fig)
        charts.append(("Volume versus mass", f.name))
    return charts


def _t(s) -> str:
    """An ISO time as 2024-03-24 07:00."""
    return str(s)[:16].replace("T", " ") if s else "-"


def _md(run, charts) -> str:
    s = run["summary"]
    L = []
    w = L.append
    w(f"# Mass balance: {s['plant']}")
    w("")
    q = s["data_quality"]
    w(f"Data: `{Path(q['source']).name}` ({q['shape']} format), {_t(q['start'])} to {_t(q['end'])}, "
      f"{q['tags_loaded']} tags used, resampled to {q['grid']}. Baseline (normal operation): "
      f"{_t(s['baseline']['start'])} to {_t(s['baseline']['end'])}.")
    w("")
    w("## Balance envelopes")
    w("")
    for e in s["envelopes"]:
        w(f"- **{e['id']}**: {', '.join(e['equipment'])}. In: {', '.join(e.get('in', [])) or 'none'}. "
          f"Out: {', '.join(e.get('out', [])) or 'none'}. Inventories: {', '.join(e.get('inventories', [])) or 'none'}.")
    for n in s["notes"]:
        w(f"- Note: {n}")
    w("")
    w("## How well the balances close in normal operation")
    w("")
    w("| Balance | Mean gap | Day-to-day spread | Expected from meter accuracy (1 sigma) | Gap, % of in | Within accuracy? |")
    w("|---|---|---|---|---|---|")
    for c in s["baseline_closure"]:
        pct = f"{c['baseline_closure_pct']:+.2f} %" if c["baseline_closure_pct"] is not None else "-"
        ok = {True: "yes", False: "no", None: "-"}[c["within_stated_accuracy"]]
        w(f"| {c['constraint']} | {c['baseline_mean']:+,.1f} {c['units']} | {c['baseline_sd']:,.1f} | "
          f"{c['stated_uncertainty_1sigma']:,.1f} | {pct} | {ok} |")
    w("")
    if s["volume_vs_mass"]:
        w("**Volume versus mass.** ")
        for v in s["volume_vs_mass"]:
            extra = (f" (metered streams only; {', '.join(v['left_out'])} left out)" if v.get("left_out") else "")
            w(f"On envelope {v['envelope']}{extra}, the raw volumes miss by {v['volume_gap_pct']:+.2f} % while "
              f"the same streams on a mass basis miss by {v['mass_gap_pct']:+.2f} %. Volumes are not conserved "
              f"when densities and temperatures differ between streams; only the mass basis is meaningful.")
        w("")
    w("## Reconciled values (baseline average)")
    w("")
    w("| Variable | Measured | Reconciled | Uncertainty (1 sigma) | Mean normalised adjustment |")
    w("|---|---|---|---|---|")
    for r in s["reconciliation_baseline"]:
        m = "unmeasured" if r["measured"] is None else f"{r['measured']:,.4g}"
        sg = "-" if r["sigma"] is None else f"{r['sigma']:,.3g}"
        na = "-" if r["mean_normalised_adjustment"] is None else f"{r['mean_normalised_adjustment']:+.2f}"
        w(f"| {r['description']} | {m} | {r['reconciled']:,.4g} | {sg} | {na} |")
    w("")
    gt = s["baseline_global_test"]
    if gt["mean_statistic"] is not None:
        w(f"Global test in the baseline: mean statistic {gt['mean_statistic']:.1f} on {gt['dof']} degrees of "
          f"freedom; {gt['share_of_windows_failing_at_5pct'] * 100:.0f} % of hourly windows fail at the 5 % level. "
          "A mean adjustment above about 2 in the table marks a meter that disagrees with the others even in "
          "normal operation: a standing bias worth a calibration check.")
        w("")
    w("## Incidents: when the balances changed, and the most likely explanation")
    w("")
    if not s["incidents"]:
        w("No incidents: the balances stayed within their normal behaviour for the whole record.")
    for i, inc in enumerate(s["incidents"], 1):
        w(f"### {i}. {inc['verdict']}")
        w("")
        w(f"- **Finding:** `{inc['id']}`, {inc['category'].lower()}, severity {inc['severity'] or 'not rated'}.")
        w(f"- **When:** alarm {_t(inc['start'])} to {_t(inc['end'])}; estimated onset {_t(inc['onset_estimate'])}.")
        if inc.get("persisting"):
            w("- **Still present when the alarm ended.** The change lasted long enough to be taken as the "
              "plant's present state, and the reference restarted from the new level. Confirm it was corrected.")
        w(f"- **Size:** {inc['magnitude_text']} ({inc['shape']}). The finding explains "
          f"{(inc['explained_by_verdict'] or 0) * 100:.0f} % of the change in the balances.")
        if inc["indistinguishable_by_balance"]:
            w(f"- **Same signature in the balances:** {'; '.join(inc['indistinguishable_by_balance'])}.")
        for e in inc["evidence"]:
            w(f"- {e}")
        if inc.get("checks"):
            w("- **Field checks:** " + " ".join(inc["checks"]))
        w("- **Other explanations, by likelihood ratio:** " + "; ".join(
            f"{r['hypothesis']} ({r['mean_glr']:.0f})" for r in inc["ranking"][:4]))
        w("")
    d = s.get("drift")
    w("## Slow drift between calibrations")
    w("")
    if d["significant"]:
        w(f"Outside the incidents, the balances drift steadily over the record. The single explanation "
          f"that fits best: **{d['finding']}** (it accounts for {d['explained_by_best'] * 100:.0f} % of the "
          f"drift). Next best: {d['runner_up']}. Slow drift like this is normal between calibrations; "
          "it is the instrument to check first at the next calibration round.")
    elif d["assessed"]:
        w("No significant drift: the balances close as well at the end of the record as at the start.")
    else:
        w("Not enough normal operation outside incidents to judge drift.")
    w("")
    w("## Charts")
    w("")
    for title, f in charts:
        w(f"![{title}]({f})")
        w("")
    w("## Data quality")
    w("")
    if q["bad_fraction"]:
        w("Share of samples flagged bad: " + ", ".join(f"{k} {v * 100:.2f} %" for k, v in q["bad_fraction"].items()) + ".")
    if q["frozen_stretches"]:
        w("Readings that did not change for 6 h or more (possible frozen transmitter): " + ", ".join(
            f"{k} ({len(v)} stretch{'es' if len(v) > 1 else ''})" for k, v in q["frozen_stretches"].items()) + ".")
    if not q["bad_fraction"] and not q["frozen_stretches"]:
        w("No bad-quality samples and no frozen readings among the tags used.")
    w("")
    w("## Limits")
    w("")
    w("- Findings are statistical signatures in plant data, not proven causes. Confirm in the field before acting.")
    w("- Hypotheses with the same signature in the balances cannot be separated by the balances alone. "
      "The report says which evidence, if any, separated them.")
    w("- Results depend on the baseline being normal operation and on the stated meter accuracies.")
    return "\n".join(L)


def _html(md_text: str, out: Path, title: str) -> str:
    """A small self-contained HTML rendering of the Markdown report."""
    lines = md_text.split("\n")
    body = []
    in_table = False
    in_list = False
    for ln in lines:
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if not in_table:
                body.append("<table>")
                in_table = True
                body.append("<tr>" + "".join(f"<th>{_inline(c)}</th>" for c in cells) + "</tr>")
            else:
                body.append("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in cells) + "</tr>")
            continue
        if in_table:
            body.append("</table>")
            in_table = False
        if ln.startswith("- "):
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"<li>{_inline(ln[2:])}</li>")
            continue
        if in_list:
            body.append("</ul>")
            in_list = False
        if ln.startswith("!["):
            alt = ln[2:ln.index("]")]
            src = ln[ln.index("(") + 1:-1]
            data = base64.b64encode((out / src).read_bytes()).decode()
            body.append(f'<figure><img alt="{html.escape(alt)}" src="data:image/png;base64,{data}"></figure>')
        elif ln.startswith("### "):
            body.append(f"<h3>{_inline(ln[4:])}</h3>")
        elif ln.startswith("## "):
            body.append(f"<h2>{_inline(ln[3:])}</h2>")
        elif ln.startswith("# "):
            body.append(f"<h1>{_inline(ln[2:])}</h1>")
        elif ln.strip():
            body.append(f"<p>{_inline(ln)}</p>")
    if in_table:
        body.append("</table>")
    if in_list:
        body.append("</ul>")
    css = """
:root{--bg:#ffffff;--ink:#1f2933;--muted:#6b7785;--rule:#e4e7eb;--accent:#2f6db5}
@media (prefers-color-scheme: dark){:root{--bg:#14181d;--ink:#e6e9ec;--muted:#9aa5b1;--rule:#2b3138;--accent:#7fb0ea}}
body{background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;
max-width:980px;margin:0 auto;padding:24px 16px}
h1{font-size:26px;margin:0 0 8px}h2{font-size:19px;margin-top:32px;border-bottom:1px solid var(--rule);padding-bottom:4px}
h3{font-size:16px;margin-top:22px;color:var(--accent)}
table{border-collapse:collapse;width:100%;font-size:13px;margin:8px 0;display:block;overflow-x:auto}
th,td{border-bottom:1px solid var(--rule);padding:5px 8px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:600}code{font-size:13px}
figure{margin:12px 0}img{max-width:100%;background:#fff;border-radius:4px}
"""
    return (f"<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' "
            f"content='width=device-width,initial-scale=1'><title>{html.escape(title)}</title>"
            f"<style>{css}</style></head><body>{''.join(body)}</body></html>")


def _inline(s: str) -> str:
    import re

    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def write_report(run, out_dir) -> tuple[Path, Path]:
    out = Path(out_dir)
    charts = _charts(run, out)
    md = _md(run, charts)
    p_md = out / "mass_balance_report.md"
    p_md.write_text(md, encoding="utf-8")
    p_html = out / "mass_balance_report.html"
    p_html.write_text(_html(md, out, f"Mass balance: {run['summary']['plant']}"), encoding="utf-8")
    return p_md, p_html
