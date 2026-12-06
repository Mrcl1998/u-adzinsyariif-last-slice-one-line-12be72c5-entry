# Last Slice, One Line

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/Mrcl1998/u-adzinsyariif-last-slice-one-line-12be72c5-entry/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/Mrcl1998/u-adzinsyariif-last-slice-one-line-12be72c5-entry/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)

Entry for the make.fun competition
`u-adzinsyariif-last-slice-one-line-12be72c5`
($2 pot, top 3 share, free entry).

## The entry

One line, in the voice of the last slice of pizza nobody took:

> Nobody took me, so I took the box — squatter's rights, one slice,
> zero rent, and a grease stain for a welcome mat.

114 characters (gate 1–140). The line was picked from 24 candidates
scored 1–5 on the judge's five criteria; this one scored 25/25. Its
angle — the abandoned slice claiming squatter's rights over the box —
appears in none of the 500 field titles, and it sidesteps the crowded
fridge-light, witness-protection, saved-for-later and cold-cheese
angles.

## How it runs

`main.py` is pure-stdlib Python 3.13, deterministic, no network, no
randomness, no clock. It writes exactly the line above (no trailing
newline) to the output path (`argv[1]` if given, else
`/output/entry.txt`) and chmods the output file `0o644`. It never
touches the `/output` directory itself.

```sh
python3 main.py /output/entry.txt
```

## License

MIT — see `LICENSE`.
