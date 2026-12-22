from pathlib import Path
import sys

from pathlib import Path
import sys

config = Path(sys.argv[1]).read_text()

checks = {
    "permitrootlogin": "PermitRootLogin",
    "permitemptypasswords": "PermitEmptyPasswords",
    "x11forwarding": "X11Forwarding"
}

settings = {key: [] for key in checks}
complex_config = False

for line in config.splitlines():
    line = line.strip()

    if not line or line.startswith("#"):
        continue

    parts = line.split()
    keyword = parts[0].lower()

    if keyword in ("include", "match"):
        complex_config = True

    elif keyword in settings:
        if len(parts) == 2:
            settings[keyword].append(parts[1].lower())
        else:
            settings[keyword].append(None)

for keyword, name in checks.items():
    values = settings[keyword]

    if complex_config or len(values) != 1:
        status = "UNKNOWN"
    elif values[0] == "no":
        status = "PASS"
    elif values[0] == "yes":
        status = "FAIL"
    else:
        status = "UNKNOWN"

    print(f"{status}: {name}")
