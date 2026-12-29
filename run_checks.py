"""Reproduce the finite examples. Pass --lean for the pinned Lean checks."""

import argparse
import difflib
from pathlib import Path
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = ("numerical_examples", "verify_examples", "check_observations", "check_timing")
PROOFS = ("LogicExample.lean", "LeanExamples.lean", "DynamicAccess.lean")


def check_python(folder):
    for stem in SCRIPTS:
        src = stem + ".py"
        saved = folder / (stem + "_output.txt")
        expected = saved.read_text(encoding="utf-8")
        actual = subprocess.check_output(
            [sys.executable, "-I", src], cwd=folder, encoding="utf-8"
        )
        if actual != expected:
            difference = difflib.unified_diff(
                expected.splitlines(True), actual.splitlines(True),
                fromfile=saved.name, tofile=src + " output"
            )
            raise SystemExit("".join(difference))
        print("PASS", src, flush=True)


def check_lean(folder):
    lean = shutil.which("lean")
    if not lean:
        raise SystemExit("Lean is missing. Install the version in lean-toolchain.")
    version = (folder / "lean-toolchain").read_text().strip().split(":v")[-1]
    banner = subprocess.check_output([lean, "--version"], cwd=folder, encoding="utf-8")
    print(banner.strip(), flush=True)
    if not re.search(r"version " + re.escape(version) + r"(?=[,\s)]|$)", banner):
        raise SystemExit("Expected Lean " + version + " from lean-toolchain.")
    for src in PROOFS:
        subprocess.run([lean, "-DwarningAsError=true", src], cwd=folder, check=True)
        print("PASS", src, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="also check all three Lean files")
    default = HERE if (HERE / "verify_examples.py").exists() else HERE / "reproducibility"
    parser.add_argument("--dir", type=Path, default=default, help="directory with the examples")
    args = parser.parse_args()
    check_python(args.dir)
    if args.lean:
        check_lean(args.dir)
    else:
        print("Lean skipped. Use --lean to include the proofs.")
