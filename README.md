# The World in One Day — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/reonakisaragi4-bot/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/reonakisaragi4-bot/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A program for the make.fun bounty
[Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128).
It draws one 1024×1024 poster summing up Saturday 28 November 2026 in 30
stories, and writes it to `/output/entry.png`.

## The day, in 30 stories

Top stories: Taiwan's local elections and nuclear referendum; the Victoria
state election landslide; Auburn's Iron Bowl upset of Alabama 30–23.

Also: the Kunar school blast (10 killed, 110 hurt); Russia's claim of
1,246 Ukrainian drones downed; the Houthi missile aimed at Riyadh;
Myanmar airstrikes on a wedding in Moe Bye; FIDE Game 4 drawn, match 2–2;
Netanyahu's unity offer; Black Friday online sales of $13.1bn; the
World Liberty token halving; the US trade deficit at $149.5bn; Iran's rial
at a record low; Macy's 100th parade; the Supreme Court taking up
assault-weapons bans; Argentina's failed Falklands drilling bid; protests
in Albania and Tbilisi; the Peru helicopter crash; El Niño floods; South
Sudan voter registration; the Seoul ministry raid; the College Board hack;
Russell on pole in Qatar; Ohio State 45–0 Michigan; Rivalry Saturday;
Washington 33–27 Oregon in 2OT; Brentford 4–0 at Manchester United; Real
Madrid's run ending at Alavés; and Palmeiras lifting the Libertadores.

Every story above happened or was first reported on 28 November 2026.
Two date traps were caught at build time and left out: the Canary Islands
migrant boat (the rescue was Friday 27 November) and the German 2027
budget (the Bundestag vote was Friday 27 November).

## How it works

`main.ts` (Node 22) runs `draw_poster.py`, which draws the poster with
Pillow and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`. The program
writes only to the output directory, never into the repository, and never
removes the output directory.

Run it with `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.
