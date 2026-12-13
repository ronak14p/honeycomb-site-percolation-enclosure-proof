from pathlib import Path
from hashlib import sha256
import platform, subprocess, time
with open("RUN_RECEIPT.md","w") as f:
    print("# CPU verification receipt\n",file=f)
    print("Run `python3 -B record.py` from the repository root to regenerate this receipt.\n",file=f)
    print("Python",platform.python_version(),platform.machine(),file=f)
    print(subprocess.check_output(["date"],text=True),file=f)
    for file in ("verify_primary.py","verify_independent.py"):
        start=time.perf_counter_ns()
        proc=subprocess.run(["python3","-B",file],capture_output=True,text=True)
        elapsed=time.perf_counter_ns()-start
        print("## `python3 -B",file+"`\n",file=f)
        print("Exit",proc.returncode,"in",elapsed,"ns. Combined stdout and stderr follow.\n",file=f)
        print("```text\n"+proc.stdout+proc.stderr+"```\n",file=f)
        proc.check_returncode()
    print("## SHA-256\n\n```text",file=f)
    for path in ("paper/honeycomb-site-percolation-enclosure.tex","certificates/bounds.json","verify_primary.py","verify_independent.py","record.py"):
        print(sha256(Path(path).read_bytes()).hexdigest(),path,file=f)
    print("```",file=f)
