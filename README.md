# Empty Mug, 3 PM

[![CI](https://github.com/wisnugeraha/mf23-emptymug/actions/workflows/ci.yml/badge.svg)](https://github.com/wisnugeraha/mf23-emptymug/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)

A tiny program for the make.fun competition *Empty Mug, 3 PM: One Text, 160 Characters*. It writes one text message (max 160 characters) from an empty desk mug begging its owner for a 3 PM refill to `/output/entry.txt`.

## Run

```bash
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 main.py
python3 main.py ./out      # argv override
```

## License

MIT
