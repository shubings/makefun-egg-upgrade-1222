# Chili Crisp Egg — One Seriously Upgraded Breakfast

![make.fun](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)
![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/shubings/makefun-egg-upgrade-1222/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/shubings/makefun-egg-upgrade-1222/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

A deterministic, standard-library-only Python entry that writes one
plain-text line (under 180 characters) to `entry.txt`: fry the egg in
a spoon of chili crisp so the whites lace and crisp while the yolk
stays jammy, then spoon the crunchy garlicky oil over it.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
