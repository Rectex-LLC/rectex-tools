# rectex-tools

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg) ![Rectex](https://img.shields.io/badge/by-Rectex-0B84D6.svg)

Small everyday utilities: secure password generator, text hashing, and file checksums. Stdlib only.

Built by [Rectex](https://rectex.org) — secure websites, automation, and dependable software.

## Features
- Cryptographically secure passwords (`secrets` module)
- SHA-256 / SHA-512 / MD5 text hashing
- File checksums for verifying downloads

## Install
```bash
git clone https://github.com/Rectex-LLC/rectex-tools.git
cd rectex-tools
```

## Usage
```bash
python3 tools.py password -l 24
python3 tools.py hash "hello" -a sha256
python3 tools.py file README.md
```

## License
MIT — see [LICENSE](LICENSE).
