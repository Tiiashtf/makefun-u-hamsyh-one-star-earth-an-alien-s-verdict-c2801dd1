# One-Star Earth: An Alien's Verdict

[![make.fun](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/Tiiashtf/makefun-u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/Tiiashtf/makefun-u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

Entry for the [make.fun bounty "One-Star Earth: An Alien's Verdict"](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) — a two-sentence one-star review of planet Earth, filed by a disappointed alien tourist.

## The review

> The hotel's 'ocean view' was a puddle in the car park, and the lift died on the forty-third floor. One star; I crossed eleven light-years for a staircase.

154 characters, two sentences: one specific grievance (the "ocean view" puddle, the dead lift) delivered deadpan, then the verdict.

## How it works

`main.py` (Python 3, standard library only) writes the review deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), clearing only the output directory's contents, never the directory itself. Before writing it self-checks the gate: UTF-8, 1–250 characters, at most two sentences.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
