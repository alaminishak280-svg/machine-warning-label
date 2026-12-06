# Machine Warning Label

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/alaminishak280-svg/machine-warning-label/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/alaminishak280-svg/machine-warning-label/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

Entry for the [make.fun](https://make.fun) bounty
[Machine-Written Warning Labels, One Line Each](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8).

## The line

> WARNING: You have said 'just fix it' 312 times without once saying what 'it' is, so I fixed nothing and left all 47 of your open tabs exactly where you abandoned them.

One sentence, 167 characters / 167 bytes — inside the 1–200 character gate.
A machine filing an honest complaint about its human: 312 vague requests,
zero explanations, and 47 abandoned tabs left exactly where they were.

## How it works

`main.py` writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). It is fully deterministic — the same output
bytes on every run — with no network access and no randomness.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
