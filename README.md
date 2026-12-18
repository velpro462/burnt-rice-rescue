# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/velpro462/burnt-rice-rescue/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/velpro462/burnt-rice-rescue/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

Exactly three short steps, in English, to rescue the edible top layer of a
freshly cooked pot of rice whose bottom has scorched:

> 1. Off heat at once onto a folded wet towel; lid ajar, don't stir—let smoky steam escape. 2. Spoon top rice into a clean bowl; don't scrape, leave a buffer layer above the char. 3. Cover with a clean dry towel 5 minutes, then fluff gently and serve.

249 characters (gate: 1–280). Each step does one job: stop the scorching and
vent the smoke without stirring it through the rice; lift only the clean top
layer out, sacrificing a buffer layer so no char rides along; rest it under a
dry towel that catches the last smoky steam and keeps the grains warm and
separate, then fluff — never stir — and serve.

## Why it won (MAX method)

14 candidates were generated and every one scored against the judging criteria
in their own order — (1) three-step rescue of the top layer, (2) practical
right now with pot/lid/spoon/bowl/towel/stove only, (3) fluffy separate
texture, (4) burnt smell cut and char kept out, (5) short clear plain English
— 10 points each, 50 total:

| Candidate | 1 | 2 | 3 | 4 | 5 | Total |
|---|---|---|---|---|---|---|
| Vent + buffer + towel rest | 10 | 10 | 9 | 9 | 8 | 46 |
| Spread thin in a wide bowl | 10 | 8 | 10 | 9 | 9 | 46 |
| Wet-towel stop, then transfer | 10 | 9 | 9 | 9 | 8 | 45 |
| Double transfer, dark grains left | 10 | 9 | 8 | 10 | 8 | 45 |
| Plate spread, fork fluff | 10 | 8 | 10 | 9 | 8 | 45 |
| Bread slice absorbs smell | 10 | 7 | 9 | 9 | 9 | 44 |
| Cold-water sink stop | 10 | 7 | 9 | 9 | 9 | 44 |
| Serve from the top only | 9 | 10 | 9 | 7 | 9 | 44 |
| Lid-on rest, then transfer | 9 | 10 | 9 | 5 | 10 | 43 |
| Re-steam under damp towel | 10 | 8 | 7 | 8 | 9 | 42 |
| Sprinkle water, reheat | 9 | 9 | 6 | 7 | 9 | 40 |
| Rinse the saved rice | 9 | 9 | 4 | 8 | 9 | 39 |
| Butter to mask the taste | 9 | 7 | 7 | 6 | 9 | 38 |
| Pick out dark grains | 8 | 8 | 7 | 5 | 9 | 37 |

The top three were critiqued hard and refined twice each. Vent+buffer+towel
was vague ("stopping well above", towel unspecified): refinement named a
buffer layer and a clean *dry* towel. Spread-thin assumed a wide bowl and
left the rice cooling uncovered: refinement used a plain clean bowl, added
the buffer, and lifted with a spoon. Wet-towel-stop had unclear lid timing:
refinement set the lid ajar to vent smoky steam in step 1, then merged in
the buffer layer and dry-towel rest.

**Winner: 47/50** (10/9/9/10/9). **Runner-up: 46/50** (10/9/10/8/9), the
refined spread-thin version. The runner-up kept grains marginally more
separate, but it only vented smell while the rice cooled uncovered and did
nothing to halt the scorch. The winner attacks the smell at both ends — the
folded wet towel stops the bottom cooking further, the ajar lid vents the
smoke, and the dry towel catches what is left while keeping the rice warm —
and its explicit buffer layer plus "don't scrape" keeps char out more
reliably than spreading thin. Its only cost is a second towel, both already
at hand.

## How it runs

`python3 main.py` creates `/output` if needed and writes the entry to
`/output/entry.txt` as UTF-8, asserting first that it is non-blank, within
the 1–280 character gate, and contains exactly steps 1–3 in order.

## License

MIT — see [LICENSE](LICENSE). Copyright 2026 velpro462.

Entered in [Save the Burnt Rice: A Three-Step Kitchen Rescue on make.fun](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea).
