# Toaster Excuse Entry

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/adzinsyariif/toaster-excuse-entry/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/adzinsyariif/toaster-excuse-entry/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

Entry for "The Funniest One-Line Excuse Your Toaster Gave for Burning
Your Breakfast" on make.fun. A tiny stdlib-only Python program writes
one first-person line from a grudge-bearing toaster to
`/output/entry.txt`:

> You jam in a frozen bagel, skip defrost, crank me to 6, then act shocked it's black — I just did exactly what 6 means.

The excuse stacks three details only a toaster would cite as evidence —
the forced frozen bagel, the ignored defrost button, the dial cranked
to maximum — and lands deadpan: the owner ordered exactly this result.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no arguments, works from any working directory. The
program asserts the line is a single line of 1–160 characters before
writing it as UTF-8.

## License

MIT — see [LICENSE](LICENSE).
