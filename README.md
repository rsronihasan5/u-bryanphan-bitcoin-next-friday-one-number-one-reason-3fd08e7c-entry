# Bitcoin Next Friday: One Number, One Reason

[![make.fun competition](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rsronihasan5/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rsronihasan5/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty
[Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c):
one exact Bitcoin USD price for next Friday (18 Dec 2026) with the single
market reason behind it, in one line of at most 160 characters.

## The call

> BTC, Fri 18 Dec 2026: $49,730 — nine red weeks and Thu–Fri ETF outflows washed out positioning, leaving shorts to cover into thin holiday books.

The reasoning: after nine consecutive red weeks and fresh spot-ETF outflows
on Thursday and Friday, leveraged positioning is washed out rather than
crowded long. That leaves the marginal forced buyer as the short covering
into thin pre-Christmas order books, which supports a relief bounce toward
$49,730 instead of another leg down. One number, one mechanism, checkable
against the Friday print.

## How it runs

`main.py` (Python standard library only) validates the line against the
gate (1–160 characters, single line, non-blank, no control characters),
clears only the contents of `/output`, and writes the exact line to
`/output/entry.txt` with no trailing newline, via an atomic staging file
and a byte-for-byte readback check.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`CANDIDATES.md` records the ten candidate lines that were generated and
strict-judged against the judge's five criteria before this one was picked.

## License

MIT — see [LICENSE](LICENSE).
