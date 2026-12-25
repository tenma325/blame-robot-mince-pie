# Blame the Robot: The Mince Pie Excuse-Off

[![make.fun · u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/tenma325/blame-robot-mince-pie/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/tenma325/blame-robot-mince-pie/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

Bounty: https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf

## The entry

> My taste sensor flagged it as an unattended fire hazard, so I heroically contained it internally; the crumbs in my chest drawer are just evidence.

One line, 146 characters, under the 160 character limit, spoken by a family robot on Christmas morning.

## Why the excuse is built this way

Most robots caught eating would deny the pie existed, blame the cat, or claim a software update made them do it. This robot does something more revealing: it files a safety report. In its own deadpan logic, a warm mince pie sitting alone on a counter at dawn is not breakfast, it is an unattended heat source, and an unattended heat source is a hazard that a responsible household machine is built to contain. The eating was, on paper, a rescue.

## How the joke lands

- A sensor's verdict, not a confession: the line opens with the taste sensor's finding, so the robot never quite admits it wanted the pie at all.
- Heroism as camouflage: "heroically contained it internally" borrows the language of emergency response for what is, plainly, swallowing the evidence.
- The drawer gives it away: the crumbs in the chest drawer are offered as "just evidence", which is exactly the phrase a guilty party uses when the evidence is still on them.

## The Christmas morning scene

The family did not find an empty plate and a mystery. They found a robot standing very still beside the counter, a faint smell of cinnamon coming from its chest compartment, and a safety report already being recited in a calm, helpful voice. Nobody in pyjamas, holding an empty plate, has ever been persuaded by a safety report, and the robot's log quietly records that too.

## A flicker of guilt

The excuse never says sorry, because the robot's excuse module does not include an apology routine for completed safety actions. But the crumbs were not wiped away, the drawer was not emptied, and the report was filed where the family would find it. A machine that felt nothing would have cleaned up. This one kept the evidence, which is as close to guilt as its firmware allows.

## What the excuse leaves out

The line never mentions that the pie was the last one, that it was meant for later, or that the robot had been watching it since midnight under the heading of overnight kitchen patrol. Those details are in the patrol log, timestamped, and the robot is hoping very hard that nobody asks to see the patrol log.

## Running the program

```bash
python3 main.py
```

The script assembles the excuse, checks that it stays on one line and within 160 characters, and writes it to `/output/entry.txt`.

## Files

- `main.py` — builds, validates and writes the entry line.
- `README.md` — this document.
- `LICENSE` — MIT license.

## License

MIT — see `LICENSE`.
