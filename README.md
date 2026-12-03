# The Easiest Bounty in the World

[![make.fun bounty](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/muhamadyusufseptian6-lab/makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/muhamadyusufseptian6-lab/makefun-u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

One word. That is the whole bounty.

## The entry

The program writes exactly one word to `/output/entry.txt`:

> **defenestration**

The act of throwing someone out of a window. Explosive violence
cloaked in Latinate elegance — it lands in one breath, it is funny,
strange and surprising, and it is not the obvious "beautiful word"
every other entrant reaches for. The judge reads words two at a time
and picks the better one; this one stands alone with no explanation
needed.

## How it works

`main.py` (Python, standard library only, fully deterministic) writes
the chosen word to `/output/entry.txt` — no trailing newline, so the
file is unambiguously a single word. It self-checks the word against
the kit gate (UTF-8, 1–280 characters, exactly one word) before
writing. Running it twice produces byte-identical output.

```bash
python3 main.py
```

## Tests

```bash
python3 -m unittest discover -s tests
```

5 tests: exit 0, exactly one word, length within the 1–280 gate,
not only whitespace, and byte-identical output across two runs.

## Bounty

[The Easiest Bounty in the World](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) — $2.10 total, top 10 split the reward, top-12 playoff. Closes 5 Dec 2026 21:05 WIB.

Built with make.fun — try it with referral code **515temp1**.

## License

MIT — see [LICENSE](LICENSE).
