# Linux Security Auditor

A small Python project I developed to practice Linux security
auditing, scripting, and automated testing.

The script checks three SSH configuration settings and reports
whether each passes, fails, or needs further review.

Currently checks:
- PermitRootLogin
- PermitEmptyPasswords
- X11Forwarding

## Usage

```bash
python3 auditor.py tests/fixtures/ssh-mixed.conf
```

## Testing

```bash
python3 tests/test_auditor.py -v
```

All test configurations are fictional. The script is read-only
and does not modify system settings or evaluate the effective
configuration of a running SSH service.

I'm looking to expand this project with additional Linux
security checks as I continue developing it.
