"""Copy the pid-to-kg skill into this repository so one download gets both skills.

    python tools/sync_pid_to_kg.py [path to the pid-to-kg repository]

pid-to-kg is developed in its own repository. Make changes there, then run this
script; never edit skills/pid-to-kg here by hand. The copy is recorded in
skills/pid-to-kg/VENDORED.md, and the pid-to-kg tests are copied to
tests/pid_to_kg so a broken copy fails this repository's test run too.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = HERE.parent / "P&ID to KG 2"
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".pytest_cache", "work", "*.pdf")


def remove_tree(path: Path) -> None:
    """Delete a folder, retrying: OneDrive and virus scanners briefly lock files."""
    import os
    import stat
    import time

    def onerror(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        time.sleep(0.5)
        func(p)

    for attempt in range(5):
        try:
            shutil.rmtree(path, onerror=onerror)
            return
        except OSError:
            time.sleep(1.0 + attempt)
    shutil.rmtree(path)


def tree_hash(root: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(root.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.name != "VENDORED.md":
            h.update(str(p.relative_to(root)).replace("\\", "/").encode())
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def version_of(src: Path) -> str:
    for line in (src / "pyproject.toml").read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("version"):
            return line.split("=", 1)[1].strip().strip('"')
    return "unknown"


def main(argv):
    src = Path(argv[1]) if len(argv) > 1 else DEFAULT_SOURCE
    skill_src = src / "skills" / "pid-to-kg"
    if not skill_src.exists():
        sys.exit(f"pid-to-kg not found at {skill_src}")
    dst = HERE / "skills" / "pid-to-kg"
    if dst.exists():
        remove_tree(dst)
    shutil.copytree(skill_src, dst, ignore=IGNORE)
    tests_dst = HERE / "tests" / "pid_to_kg"
    if tests_dst.exists():
        remove_tree(tests_dst)
    shutil.copytree(src / "tests", tests_dst, ignore=IGNORE)
    # the tests sit one folder deeper here (tests/pid_to_kg instead of tests)
    for f in tests_dst.glob("*.py"):
        text = f.read_text(encoding="utf-8")
        text = text.replace("Path(__file__).resolve().parent.parent", "Path(__file__).resolve().parents[2]")
        text = text.replace("Path(__file__).resolve().parents[1]", "Path(__file__).resolve().parents[2]")
        f.write_text(text, encoding="utf-8")
    for name in ("LICENSE",):
        if (src / name).exists():
            shutil.copy2(src / name, dst / f"{name}.pid-to-kg")
    (dst / "VENDORED.md").write_text(
        "# Bundled copy of pid-to-kg\n\n"
        "This folder is a copy of the pid-to-kg skill, bundled so that one download\n"
        "gives both the mass balance skill and the P&ID to knowledge graph converter.\n"
        "Do not edit it here: change pid-to-kg in its own repository and run\n"
        "`python tools/sync_pid_to_kg.py`.\n\n"
        f"| | |\n|---|---|\n| version | {version_of(src)} |\n"
        f"| copied | {dt.date.today().isoformat()} |\n| content hash | {tree_hash(dst)} |\n",
        encoding="utf-8")
    print(f"copied pid-to-kg {version_of(src)} -> {dst}")


if __name__ == "__main__":
    main(sys.argv)
