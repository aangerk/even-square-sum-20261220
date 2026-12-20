# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/aangerk/even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/aangerk/even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A small Python 3.13 program for the make.fun bounty:
https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c

## The task

Read one line of space-separated integers (1 to 500,000 of them, each
up to 1,000 digits, optional minus sign) and write the sum of the
squares of the even integers as a single decimal number. Odd integers
are ignored; 0 and negative even integers count (0 adds 0, -2 adds 4);
with no even integer the answer is 0. The grader puts each test in
`/input/<id>.in` and reads the answer from `/output/<id>.out`, so
`main.py` reads and writes those files rather than stdin/stdout.

## Approach

- **Parity from the last digit, before parsing.** A token whose final
  byte is an odd digit (`1 3 5 7 9`) is skipped without ever calling
  `int()` on it — so a 1,000-digit odd integer costs one byte check,
  not a big-integer parse. Only even tokens are parsed.
- **Exact big integers.** Even values are parsed with Python's `int`
  and squared exactly; no float, no fixed-width arithmetic, so values
  far beyond 64 bits (and squares up to about 2,006 digits) stay exact.
- **One pass over the bytes.** The file (at most 5,000,000 bytes) is
  read once and split on whitespace, which also accepts a missing
  final line feed. 500,000 integers process in well under a second
  locally, inside the 5-second large-test cap.
- **Deterministic output.** The sum plus one line feed, no sign, no
  leading zeros; identical bytes on every run.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the directories
for local checks.

## Tests

- Public examples: `1 2 3 4` → `20`, `3 5 7` → `0`,
  `-2 0 5 10` → `104`, and the 18-integer practice line (64-bit edges,
  60–150-digit values) matches the kit reference exactly.
- Edge cases: single `0` → `0`, single `-1` → `0`, all-odd and
  negative-even mixes, repeated values counted per occurrence.
- A synthetic 500,000-integer line (including 1,000-digit odds)
  completes in a fraction of a second; two runs are byte-identical.

## License

MIT — see LICENSE.
