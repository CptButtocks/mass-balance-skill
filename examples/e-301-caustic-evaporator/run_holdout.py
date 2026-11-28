"""Run the mass balance blind on a held-out HistorianSim dataset of E-301.

    python run_holdout.py <HistorianSim dataset folder> <name>

The model built for the example is reused unchanged: the plant, its meters and
the process description are the same, only the period differs. The skill gets a
copy of the blind files only (historian data, tag list, process description),
never FAULT_ANSWER_KEY.md or metadata/. Results go to holdout/<name>/results.
Score them afterwards with score_against_key.py.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
MB = HERE.parents[1] / "skills" / "mass-balance" / "scripts" / "mb.py"
BLIND_FILES = ("historian_10s.parquet", "tags.csv", "PROCESS_DESCRIPTION.md")


def main(dataset: str, name: str) -> None:
    src = Path(dataset).resolve()
    blind = src.parent / f"{src.name}-blind"
    blind.mkdir(exist_ok=True)
    for f in BLIND_FILES:
        shutil.copy2(src / f, blind / f)

    work = HERE / "holdout" / name
    work.mkdir(parents=True, exist_ok=True)
    model = json.loads((HERE / "model.json").read_text(encoding="utf-8"))
    model["data"]["history"] = str(blind / "historian_10s.parquet")
    model["data"]["tags"] = str(blind / "tags.csv")
    model["data"]["kg"] = str(HERE / "kg-work" / "kg")
    # The process description says the first 14 days are normal operation.
    ts = pd.read_parquet(blind / "historian_10s.parquet", columns=["timestamp"])["timestamp"]
    t0 = pd.Timestamp(ts.min())
    model["baseline"]["start"] = str(t0)
    model["baseline"]["end"] = str(t0 + pd.Timedelta("14D"))
    (work / "model.json").write_text(json.dumps(model, indent=1), encoding="utf-8")

    subprocess.run([sys.executable, str(MB), "check", "--model", str(work / "model.json")], check=True)
    subprocess.run([sys.executable, str(MB), "run", "--model", str(work / "model.json"),
                    "--out", str(work / "results")], check=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
