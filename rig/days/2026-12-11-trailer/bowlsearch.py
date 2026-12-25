import subprocess, sys
for base in range(int(sys.argv[1]), int(sys.argv[1]) + int(sys.argv[2])):
    out = subprocess.run(["python3", "bowl.py", str(base), "-1"], capture_output=True, text=True, timeout=400).stdout
    print(base, [l[:90] for l in out.splitlines() if "'W'" in l or "FOUND" in l], flush=True)
