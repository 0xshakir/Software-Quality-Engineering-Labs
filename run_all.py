# Runs every task script and saves its terminal output to <lab folder>/Output/results.
# Usage:  python run_all.py            (visible browser)
#         HEADLESS=1 python run_all.py (no browser window)
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for script in sorted(root.glob("*/Tasks/Task-*/*.py")):
    task_dir = script.parent
    lab_dir = task_dir.parents[1]
    results = lab_dir / "Output" / "results"
    results.mkdir(parents=True, exist_ok=True)
    out_file = results / f"{task_dir.name.lower()}-output.txt"
    print(f"Running {script.relative_to(root)} ...")
    proc = subprocess.run([sys.executable, script.name], cwd=task_dir,
                          capture_output=True, text=True)
    out_file.write_text(proc.stdout + ("\n--- stderr ---\n" + proc.stderr if proc.stderr else ""),
                        encoding="utf-8")
    print(f"   exit code {proc.returncode} -> {out_file.relative_to(root)}")
