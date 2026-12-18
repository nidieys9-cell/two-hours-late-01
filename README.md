# Two Hours Late, One Perfect Excuse

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/nidieys9-cell/two-hours-late-01/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/nidieys9-cell/two-hours-late-01/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

## Entry

> Boss, sorry, leaving now, I'll stay late — woke up two hours late. Slept through my neighbor's 7 a.m. drum practice. I hate drums.

One text message, 24 words, 130 characters, inside the competition's
25-word / 180-character gate. `main.py` writes the fixed line to
`/output/entry.txt` (UTF-8, no trailing newline), validating the
single-line, word-count, and character-count gates — plus rejecting tabs,
control characters, and leading/trailing whitespace, which would silently
inflate the character count — before writing and reading the file back to
verify. No network access, no randomness — every run is byte-identical.

## How it was chosen

The line was picked from a 36-candidate pool in two elimination rounds.
Round one scored every candidate on the judge brief — on-topic as a late
text to a boss first, then funniest absurd excuse, relatability of the
overslept panic, originality, and credibility as a real panicked text —
cutting pure wolf-crying visuals with no joke, the saturated frames
(alarm failure, traffic, the dog, dead phone, snooze button, time zones,
dreaming of already being at work, blackout curtains, the cat on the
chest), and duplicate mechanisms down to their single strongest version
(office-microwave punishment over fridge/meeting/donuts; drum practice
over jackhammer, leaf blower, and fire-alarm test). Round two refined the
eight survivors' wording — hook in the first clause, punch word last, no
filler. The finalists were melatonin gummies mistaken for vitamins, a
sleep app calling it "excellent recovery," begging for any punishment but
the office microwave, hugging a pillow like it pays rent, a weighted
blanket outranking everyone, and sleeping like it was the job.

The winner does four jobs in its first clause — address, apology, already
leaving, make-up-time promise — which is the exact shape of a real
overslept text. The excuse is absurd but concrete: sleeping through a
neighbor's 7 a.m. drum practice proves how deep the sleep was better than
any alarm story, everyone who has had that neighbor feels it, and the
closing "I hate drums" saves the punch for last, with the drum/drums echo
landing it. The fragment sentences keep it credible as something typed
while running out the door.

## Run it

```sh
python3 main.py                                    # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/two-hours-entry.txt python3 main.py  # local check
```

Requires Python 3, standard library only.

## License

MIT — see `LICENSE`.
