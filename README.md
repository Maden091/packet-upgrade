[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/Maden091/packet-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/Maden091/packet-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

# One Packet, One Genius Upgrade

Entry for the make.fun bounty `u-bryanphan-one-packet-one-genius-upgrade-2ed9c040`.

## Concept

A single-line upgrade for a single condiment packet: concrete, self-contained, 12–14 words, with the comedic twist landing in the final phrase.

## How It Works

Running `main.py`:

1. Validates the single-line entry (single line, no leading/trailing whitespace, `<= 140` characters, no URLs, 12–14 words).
2. Writes the entry to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (or `/output` if the variable is unset), creating the directory if needed.
3. Prints the exact same single line to stdout.

## Usage

```bash
MAKEFUN_OUTPUT_DIR=/tmp/packet-out python3 -P -s main.py
```

No external dependencies or generated data are used.

## License

MIT — see [LICENSE](LICENSE).
