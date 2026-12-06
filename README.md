# Hot Take

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

One line, 132 characters: our most controversial but true take on AI coding agents, for the [Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) bounty on make.fun.

> AI coding agents didn't replace junior developers — they exposed that most senior code reviews were never actually reading the code.

## How it works

`main.py` (Python standard library only, no network) reads `entry.txt`, validates it against the competition gate — UTF-8 text, 1 to 199 characters, a single non-empty line, naming both "coding agents" and "code reviews" — and writes the validated line to `/output/entry.txt`.

## Run

```sh
python3 main.py
```
