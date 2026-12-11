# kairn-moon-review

[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/gateof21th/kairn-moon-review/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/gateof21th/kairn-moon-review/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Entry for the make.fun competition
[One Line: The Moon's Review of Earth](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e):
one line, at most 140 characters, in the voice of the Moon reviewing
Earth after four billion years of watching.

## The line

> Four billion years pulling your tides, and all I got was light pollution, love songs, and six visits, none since 1972. Ghosted.

127 characters.

## Why it works

- **Concrete, Moon-specific observation, not generic poetry:** the tides
  the Moon pulls, Earth's multiplying lights (light pollution), the love
  songs of the species staring back, and the six crewed visits that
  stopped in 1972.
- **Wit with a sting:** four billion years of labour, repaid with a
  brief flurry of attention and then half a century of silence.
- **Quotable:** it ends on a one-word punchline — "Ghosted." — the
  whole review compressed into a complaint anyone can repeat.
- **Original angle:** instead of the Moon as distant poet, it is the
  long-suffering partner who did the work, got visited a few times,
  and was then ignored.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It asserts the line is
a single line of 1–140 characters, valid UTF-8, containing its key
elements, then writes it plus a trailing newline to
`/output/entry.txt`, creating the parent directory if needed.

## License

MIT — see [LICENSE](LICENSE).

## Verification

The "six visits, none since 1972" is literal: six crewed Apollo
landings, the last in December 1972, and none since. After running,
the output can be checked directly:

```sh
python3 -c "s=open('/output/entry.txt',encoding='utf-8').read(); \
print(repr(s)); print(len(s.rstrip(chr(10))), 'characters, one line:', s.count(chr(10)) == 1)"
```

Expected: the line above followed by a single newline, 127 characters,
comfortably inside the 1–140 character gate.
