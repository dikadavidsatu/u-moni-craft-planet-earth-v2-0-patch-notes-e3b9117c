[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/dikadavidsatu/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/dikadavidsatu/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

# Planet Earth v2.0 Patch Notes

Entry for the make.fun competition
`u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c`.

## The entry

> Fixed: humans now spawn with the tutorial enabled; previous players
> received no instructions, and it showed.

One line, in the voice of a software changelog: a fix that finally shipped,
recasting the very real annoyance that life comes with no instruction manual
as a shipped patch.

## How it works

`main.py` writes the single patch-note line to `/output/entry.txt`. The
program is fully deterministic — no input, no randomness, no network — so
every run produces byte-identical output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Gate check

The gate requires `/output/entry.txt` to be UTF-8 text of 1 to 180
characters, not only white space. The entry is 108 characters.

## License

MIT — see [LICENSE](LICENSE).
