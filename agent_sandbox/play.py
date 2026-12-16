"""Run a single autonomous FLE game with bounded steps and wall time."""
import argparse
import datetime
import os
from pathlib import Path
import signal
import subprocess
import sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", required=True, help="Inspect provider/model")
    p.add_argument("--steps", type=int, default=50)
    p.add_argument("--minutes", type=int, default=20)
    p.add_argument("--vision", action="store_true")
    a = p.parse_args()
    if not 1 <= a.steps <= 5000 or not 1 <= a.minutes <= 480:
        p.error("steps must be 1–5000; minutes must be 1–480")
    root = Path(__file__).resolve().parents[1]
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    logs = root / ".fle" / "playground" / stamp
    logs.mkdir(parents=True)
    cmd = [sys.executable, "-m", "fle.run", "inspect-eval", "--sandbox",
           "--task-type", "unbounded", "--model", a.model,
           "--trajectory-length", str(a.steps), "--limit", "1",
           "--epochs", "1", "--max-connections", "1", "--log-dir", str(logs)]
    if a.vision:
        cmd.append("--vision")
    print(f"Logs: {logs}", flush=True)
    proc = subprocess.Popen(cmd, cwd=root, start_new_session=True)
    try:
        return proc.wait(timeout=a.minutes * 60)
    except (KeyboardInterrupt, subprocess.TimeoutExpired):
        print("Stopping run; check Docker for leftover containers.", file=sys.stderr)
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait(timeout=15)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
        except ProcessLookupError:
            pass
        return 130

if __name__ == "__main__":
    sys.exit(main())
