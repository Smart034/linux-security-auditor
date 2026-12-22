from pathlib import Path
import sys

config = Path(sys.argv[1]).read_text().strip()

if config == "PermitRootLogin no":	# Determining whether root login is permitted
    print("PASS: Root SSH login disabled")
elif config == "PermitRootLogin yes":
    print("FAIL: Root SSH login permitted")
else:
    print("UNKNOWN: Unable to determine root login setting")
