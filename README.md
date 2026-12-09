# Describe Your Cat in One Line

A one-line description of my cat Mochi — a grey tabby who runs the house
like a landlord: rent in kibble, a 4 a.m. face inspection, and an eviction
from my own chair. The twist at the end flips the owner–pet relationship:
I pay on time.

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/nanasjsjs216-glitch/cat-oneline/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/nanasjsjs216-glitch/cat-oneline/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

Bounty page: https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e

## Entry

> Mochi, my grey tabby, collects rent in kibble, inspects me at 4 a.m. by sitting on my face, and evicted me from my own chair — I pay on time.

The entry is 141 characters (limit: 200). It names the cat (Mochi), her
colour (grey tabby), and three concrete behaviours — rent in kibble, the
4 a.m. face inspection, and the chair eviction — so no other cat could
wear this line. The em dash (U+2014) before the closing twist is a single
Unicode character that keeps the line visually unbroken.

## Usage

```sh
python3 main.py
python3 main.py --output /tmp/entry.txt
```

The default output is `/output/entry.txt`. The `--output` flag writes to a
different path instead. The file contains the entry bytes exactly, with no
trailing newline, and is created with mode `0644`.

## How it works

- **Stdlib only** — `main.py` uses only `argparse`, `os`, and `sys`; no
  network, no clock, no randomness, so every run is deterministic.
- **Validation first** — before anything is written, the entry is checked:
  non-empty, a single line (no `\n` or `\r`), no control characters, at
  most 200 characters, and valid UTF-8. A failed check raises `ValueError`,
  exits non-zero, and leaves no partial file behind.
- **Atomic write** — the entry is written to a temporary `.tmp` file,
  flushed and synced, then renamed into place, so the output is never
  half-written.
- **Exact bytes** — the output holds the entry's UTF-8 bytes exactly as
  written in the source constant; nothing is added or trimmed.

## Verification

Run the program three times to different files and compare:

```sh
python3 main.py --output /tmp/cat-out-1.txt
python3 main.py --output /tmp/cat-out-2.txt
python3 main.py --output /tmp/cat-out-3.txt
sha256sum /tmp/cat-out-1.txt /tmp/cat-out-2.txt /tmp/cat-out-3.txt
```

All three outputs are byte-identical: 141 characters, last byte `.`
(no trailing newline), file mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
