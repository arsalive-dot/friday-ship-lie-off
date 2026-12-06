# The Friday Ship Lie-Off

[![Bounty](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=friday-ship-lie-off)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/arsalive-dot/friday-ship-lie-off/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=friday-ship-lie-off)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/arsalive-dot/friday-ship-lie-off/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=friday-ship-lie-off)

A [make.fun](https://make.fun) bounty entry for **The Friday Ship Lie-Off**: a program that writes one line of 140 characters or fewer — the most convincing lie a developer tells themselves right before shipping on a Friday.

## The entry

> Nobody deploys on Fridays except me, I already told standup it's live, so the rollback plan is me checking Slack from the pub on Saturday.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt` via a temporary file, an atomic `os.replace`, and `chmod 644`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
