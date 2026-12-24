import subprocess, sys

def test_runs():
    r = subprocess.run([sys.executable, 'main.py'], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip()
