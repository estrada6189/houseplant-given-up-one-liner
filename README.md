# One Line From a Houseplant That Has Given Up

[![make.fun bounty](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![rank](https://make.fun/badge/estrada6189/houseplant-given-up-one-liner/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![reward](https://make.fun/badge/estrada6189/houseplant-given-up-one-liner/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

One line, 160 characters or fewer, spoken by a houseplant that has quietly given up — on its owner, on the watering schedule, on pretending the windowsill is fine.

> Day 23 without water, three leaves left. I stopped leaning toward the window; it was embarrassing. The cactus you bought to replace me is dying too.

**Verified count:** 148 characters (gate: 1–160 chars, single line).

## Explanation

The plant's surrender is physical, not declared: it has stopped leaning toward the window. Leaning is the one hopeful thing a houseplant visibly does — it reaches for light because reaching is all it has — so stopping is what giving up looks like from inside a pot. "It was embarrassing" gives the resignation a personal sting: the plant is not begging anymore, it is ashamed it ever reached. Then the last sentence turns the accusation outward. The owner did not just neglect this plant; the owner already bought its replacement, a cactus — the plant people buy precisely because it is supposed to survive neglect — and the cactus is dying too. That final "too" is the verdict: the problem was never the plant. Anyone who has killed a houseplant, then killed the "unkillable" replacement, feels accused immediately.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line and 1–160 characters, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-test python3 -P -s main.py
cat /tmp/houseplant-test/entry.txt
```

## Why this line

Selection rule: specificity first. Ten candidates were drafted, then compared pairwise with one question — "which is most specific and feels most real?" — not "which is funniest in general?" Any line that could fit any neglected-thing joke was discarded. The winner also had to pass two extra tests: a **receipt test** (one exact, proof-like detail only this plant could report — a count, a day, a named object) and an **escalation test** (the closing raises the stakes with evidence, a consequence, or a third party, instead of merely describing). It was also checked against the judge's brief: clearly the plant speaking with a grievance only a houseplant would have, an immediate accusation for anyone who has killed a plant, deadpan and resigned with no winking, and compact and clean.

### Candidates

1. "Nineteen days since water. I dropped my last three leaves on Tuesday so you'd notice. You stepped over them. The fake fern gets dusted Sundays."
2. "You moved me to the hallway in March for 'more light.' There is no window in the hallway. I have accepted this. Tell the monstera."
3. "Day 23 without water. I stopped leaning toward the window last week. It was embarrassing for both of us. The cactus you bought to replace me is also dying."
4. "You talk to me when you're sad and water me when you remember. Both stopped in October. I keep the brown leaf you keep pretending is new growth."
5. "Four leaves left. You called me 'low maintenance' to your friend on speakerphone. I heard you. I am being low maintenance now."
6. "The watering can has been empty since the 9th. It's right next to me. So is the new succulent with its own name tag. Mine says 'plant.'"
7. "You rotate me so I grow evenly. I have one green side. The other side faces the wall and has made peace with it. Your guests only see the green side."
8. "I used to drop a leaf when I was thirsty. You bought a rug to catch them. Six leaves on the rug now. I am out of warnings."
9. "Three weeks in the bathroom because steam is 'good for me.' The mirror has more light than I do. I have stopped reaching. The mold is thriving."
10. "You said 'grow' every morning in June. You stopped in July. So did I. The spider plant you talk to now should know this."

### Pairwise specificity rounds

- **Round 1 — generic cull:** #5 (the "low maintenance" speakerphone pun), #10 (June/July "grow" routine) and #7 (one green side, guests see the good side) were cut first. #5 is a pun wearing a plant costume — it winks, and the brief rewards deadpan resignation, not wordplay. #10 has clean month receipts but its grievance (being talked to, then not) could be spoken by a pet or a partner. #7's rotation detail is genuinely plant-specific, but it carries no count or date, and "your guests only see the green side" decorates rather than escalates.
- **Round 2 — receipts vs. voice:** #2 (moved to a windowless hallway in March, "Tell the monstera") beat #9 (three weeks of bathroom steam, thriving mold): the hallway lie is a sharper, more personal betrayal than stock bathroom-plant advice, and warning the monstera is a real third-party escalation. #6 (empty watering can since the 9th, the succulent's name tag vs. a tag that says "plant") beat #4 (October silence, the brown leaf passed off as new growth) on physical evidence — a name tag is an object you can picture, while the brown leaf only accuses. #1 (nineteen days, three leaves dropped on Tuesday, stepped over, the fake fern dusted on Sundays) then beat #6: its receipt is denser and its accusation is physical — the owner stepped over the evidence, and even the fake plant gets weekly care.
- **Round 3 — final:** #3's lineage vs. #8 vs. #1. #8 (a rug bought to catch warning leaves, six leaves on it, "I am out of warnings") has the single best twist — the owner treated the symptom instead of watering — but a rug bought for leaves is a slightly less universal household image, and its escalation (no warnings left) stays implicit. #1 is excellent on receipts and escalation, but its plant is still signaling, dropping leaves "so you'd notice"; it has not fully given up. The winner's plant has: it stopped leaning toward the window, which is the most plant-only behavior in the set — only a plant can surrender by ceasing to reach for light. It passes the receipt test twice (day 23, three leaves left) and the escalation test with a third party that convicts the owner: the replacement cactus, the famously unkillable plant, is dying too. The neglect is no longer one plant's bad luck; it is a pattern with a second victim.

### Sharpening

- **Before:** "Day 23 without water. I stopped leaning toward the window last week. It was embarrassing for both of us. The cactus you bought to replace me is also dying." (155 chars)
- **After:** "Day 23 without water, three leaves left. I stopped leaning toward the window; it was embarrassing. The cactus you bought to replace me is dying too." (148 chars)

Three sharpening moves: a second receipt was added up front ("three leaves left"), so the opening reports both the time and the body count before any feeling is named; the vague "last week" and the softening "for both of us" were cut and the two middle clauses fused with a semicolon, making the shame flatter and more deadpan — the plant no longer shares the embarrassment, it just states it; and "is also dying" became "is dying too," moving the pattern-word to the very end so the line closes on the accusation rather than on the verb. Shorter, colder, and the last word is the one that convicts.
