# Security Policy

## Supported Versions

Only the latest commit on the `main` branch and the latest tagged release (`v1.x`) receive security fixes.

| Version | Supported |
| --- | --- |
| `v1.0.x` / `main` | Yes |
| Older commits | No |

## Scope

Holy Order is a local single-player Godot 4 game prototype with a Python launcher (`launch-holy-order.py`) and procedural audio generator (`assets/make_audio.py`). It makes no network calls and requires no elevated privileges.

Security-relevant issues include:

- Command or argument injection in `launch-holy-order.py` or desktop integration files
- Unsafe file writes, lock handling, or path traversal outside the project/runtime directories
- Malicious or unexpected third-party asset/dependency issues

## Reporting a Vulnerability

Please use GitHub's **private vulnerability reporting**:

1. Open the repository's **Security** tab on GitHub.
2. Select **Report a vulnerability** to open a private security advisory.

Please do not open a public issue for an undisclosed security vulnerability. Include the affected file, reproduction steps, and your OS/Python/Godot version.
