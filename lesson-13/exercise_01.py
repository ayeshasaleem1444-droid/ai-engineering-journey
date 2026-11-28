import sys

sys.path.insert(0, "code")
from main import format_report, run_demo

print(format_report(run_demo(seed=7)))
print()
print(format_report(run_demo(seed=8)))
