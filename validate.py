import os
import sys

required_files = ["README.md", "calculator.py", "requirements.txt"]
errors = []

for filename in required_files:
    if not os.path.exists(filename):
        errors.append("Missing file: " + filename)

if os.path.exists("README.md"):
    if os.path.getsize("README.md") == 0:
        errors.append("README.md is empty")

if errors:
    for error in errors:
        print(error)
    sys.exit(1)
else:
    print("All checks passed")
