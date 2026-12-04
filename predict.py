
import subprocess
import sys

# Pass the input filename and other command options to src/predict.py
subprocess.run(
    [sys.executable, "src/predict.py", *sys.argv[1:]],
    check=True
)
