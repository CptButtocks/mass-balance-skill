"""Score a mass balance run against the HistorianSim answer key for E-301.

    python score_against_key.py <results/supporting_files/results.json> <HistorianSim dataset folder>

Run it only after the mass balance has been run blind. The skill never reads
the answer key; this script does, afterwards, to measure the skill.

What a mass balance should and should not find on E-301:

* Balance faults (a meter, densitometer or analyzer error, or a real loss) should
  raise an incident with the right explanation.
* Only the primary verdict counts as correct. When the skill says two
  explanations are equally consistent and the right one is the second, the
  outcome is AMBIGUOUS: useful to an engineer, but not a diagnosis.
* Process and control faults that do not change what enters or leaves (heater
  fouling, utility problems, valve stiction, a weaker feed) should not. An
  incident on one of them is a false alarm.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

# cause -> (what the verdict must contain, what the evidence must contain or None)
EXPECTED = {
    "RC-A1": ("FIC-201", None),
    "RC-A2": ("FI-203", None),
    "RC-A3": ("Real loss", None),
    "RC-A4": ("Real loss", "AI-402"),
    "RC-A5": ("DI-201", None),
    "RC-A6": ("FI-302", None),
    "RC-B1": ("AI-203", None),
    "RC-B2": ("AI-201", None),
}


def main(results_path, dataset_dir):
    res = json.loads(Path(results_path).read_text(encoding="utf-8"))
    gt = json.loads((Path(dataset_dir) / "metadata" / "ground_truth.json").read_text(encoding="utf-8"))
    t0 = pd.Timestamp(res["data_quality"]["start"])
    eps = [e for e in gt["episodes"] if e["class"] == "fault"]
    incs = [dict(i, s=pd.Timestamp(i["start"]), e=pd.Timestamp(i["end"])) for i in res["incidents"]]
    used = set()
    rows = []
    for ep in eps:
        on = t0 + pd.Timedelta(seconds=ep["true_onset_s"])
        off = t0 + pd.Timedelta(seconds=ep["true_end_s"])
        cause = ep["true_root_cause"]
        hits = [k for k, i in enumerate(incs) if i["s"] <= off + pd.Timedelta("2D") and i["e"] >= on]
        for k in hits:
            used.add(k)
        if cause in EXPECTED:
            want, ev = EXPECTED[cause]
            if not hits:
                outcome = "MISSED"
            else:
                i = incs[hits[0]]
                primary, _, alts = i["verdict"].partition("Equally consistent with the balances:")
                has_ev = ev is None or any(ev in x for x in i["evidence"])
                if want in primary and has_ev:
                    outcome = "CORRECT"
                elif want in alts:
                    outcome = "AMBIGUOUS, RIGHT ANSWER LISTED"
                else:
                    outcome = "DETECTED, WRONG EXPLANATION"
        else:
            outcome = "FALSE ALARM" if hits else "correctly silent"
        rows.append({"episode": ep["episode_id"], "cause": cause, "label": ep["true_root_cause_label"],
                     "severity": ep["severity"], "onset_day": round(ep["true_onset_s"] / 86400, 1),
                     "balance_fault": cause in EXPECTED, "outcome": outcome,
                     "skill_said": incs[hits[0]]["verdict"] if hits else "",
                     "detected_day": round((incs[hits[0]]["s"] - t0) / pd.Timedelta("1D"), 1) if hits else None})
    stray = [i for k, i in enumerate(incs) if k not in used]
    bal = [r for r in rows if r["balance_fault"]]
    non = [r for r in rows if not r["balance_fault"]]
    summary = {
        "balance_faults": len(bal),
        "correct": sum(r["outcome"] == "CORRECT" for r in bal),
        "ambiguous_right_answer_listed": sum(r["outcome"].startswith("AMBIGUOUS") for r in bal),
        "detected": sum(r["outcome"] != "MISSED" for r in bal),
        "non_balance_faults": len(non),
        "false_alarms_on_other_faults": sum(r["outcome"] == "FALSE ALARM" for r in non),
        "incidents_with_no_fault": len(stray),
    }
    print(pd.DataFrame(rows).to_string(index=False))
    for i in stray:
        print(f"incident with no fault: {i['start']} -> {i['end']}: {i['verdict']}")
    print(json.dumps(summary, indent=1))
    return rows, summary, stray


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
