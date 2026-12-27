import subprocess, sys, tempfile, pathlib
def run(*a): return subprocess.run([sys.executable,"bin/clonetax.py",*a],capture_output=True,text=True)
with tempfile.TemporaryDirectory() as d:
    out=str(pathlib.Path(d)/"decoys")
    r=run("init","--name","demo","--out",out,"--count","5")
    assert r.returncode==0, r.stderr
    assert (pathlib.Path(out)/"canary.txt").exists()
    r=run("audit",out); assert r.returncode==0, r.stdout
print("tests pass")
