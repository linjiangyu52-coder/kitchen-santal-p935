# Cardamom Last: A 100 g Kitchen Santal

[![make.fun competition](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/linjiangyu52-coder/kitchen-santal-p935/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/linjiangyu52-coder/kitchen-santal-p935/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

An entry for the make.fun competition
[Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce):
a beginner DIY perfume recipe of at most 1000 characters, inspired by
the publicly known Santal 33 notes, with grams for a 100 g batch,
mixing and maceration steps, a curing time and a patch-test warning.

## The angle

Most kitchen recipes list ingredients and stop. This one is ordered by
what a beginner should smell as they build: the powdery ambrox-and-iris
base first (the Santal 33 signature), then the sandalwood, cedar,
leather and papyrus woods, then violet, and the bright cardamom last
so its green sparkle is not buried. Dilute materials are named with
their strengths (ambrox and iris at 10% in DPG, violet leaf at 1%) so
the bottles a first-time maker buys match the grams on the page, and
the amounts total exactly 100.0 g: 85 g of perfumer's alcohol carrying
15 g of fragrance materials, a wearable strength rather than a
concentrate that still needs diluting.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the recipe, writes nothing
```

The program self-tests before writing: ingredients total 100.0 g,
every one of the eight notes is named with a gram amount, the entry is
at most 1000 characters, the base is built before the cardamom goes
in, and the curing time and patch-test warning are present.

## License

MIT — see [LICENSE](LICENSE).
