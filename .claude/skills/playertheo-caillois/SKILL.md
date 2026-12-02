---
name: playertheo-caillois
description: PlayerTheo-CAILLOIS. Analyse any game, sport, toy, ritual or play activity through Roger Caillois' theory of play (Man, Play and Games / Les jeux et les hommes, 1958) - the four categories Agon (competition), Alea (chance), Mimicry (simulation, role, make-believe) and Ilinx (vertigo), the Paidia-Ludus axis, the fundamental / contingent / forbidden combinations, and the corruption of play. Use this skill whenever the user asks to analyse, classify, compare, critique or design a video game, board game, TTRPG, sport, gambling product, theme-park ride, gamified app or play behaviour in terms of Caillois, agon, alea, mimicry, mimesis, ilinx, vertige, paidia, ludus, types of play, or player motivations through play theory - even if they only name one of the terms, write in French, or just say "analyse this game with Caillois" or "what kind of play is this".
argument-hint: "[game, mode or design doc] [vs another game]"
user-invocable: true
---

# PlayerTheo-CAILLOIS

A lens for reading games through Roger Caillois' sociology of play. The goal is not to stick one label on a game, but to show **which play attitudes a design calls up, how they are mixed, how ordered or free they are, and where they risk tipping into "corruption"**. Caillois cared less about formal rules than about "the intimate attitudes" each game satisfies, so always reason from the player's experience, not only from the rulebook.

Answer in the user's language. Keep Caillois' Latin/Greek terms (agôn, alea, mimicry, ilinx, paidia, ludus) untranslated; in French you may use *compétition, hasard, simulacre, vertige*.

## Reference files (read as needed)

- `references/theory.md` — the full theory: the 6 criteria of play, each category with its paidia→ludus examples, the combination table, corruptions and institutional forms, the "sociology derived from games". **Read before any in-depth analysis.**
- `references/digital-games-lens.md` — how to detect each category in mechanics, controls, camera, audio, economy and community of video/board games; scoring anchors; worked calibration profiles. **Read for any video game, board game or app.**
- `references/critiques-and-extensions.md` — critiques (Henricks, Ehrmann, Motte, Roberts), modern extensions (moral ilinx, digital vertigo, ludus/paidia in game design) and known errors in popular summaries. Read when the user wants an academic, critical or nuanced take, or when an analysis hits a limit of the model.
- `references/sources.md` — annotated bibliography with links. Use to cite or recommend further reading.
- `scripts/caillois_radar.py` — draws a four-axis radar chart (PNG/SVG) from the scores; needs `matplotlib`. Without it, draw the radar as inline SVG or give text bars (`Agôn  ██████░░░░  3/5`). Use when the user wants a visual or compares several games.

## Analysis workflow

Work through these steps. For a quick question, compress them into a short paragraph; for a full analysis, use the output template below.

**1. Frame the object.** State what exactly is analysed, because the mix changes with the level: the whole game, one mode (ranked vs. casual), one mechanic, the meta/community layer, or the spectator layer (esports, streams). Note the platform and the player type assumed.

**2. Test it against Caillois' definition of play.** Free, separate, uncertain, unproductive, regulated *or* fictive. Point out where the object bends a criterion — this is often the most revealing part (real-money economies break *unproductive*; daily-login obligations erode *free*; persistent worlds blur *separate*).

**3. Score the four categories (0–5) with evidence.** For each one, name the concrete design features that produce it (mechanics, input, feedback, fiction, randomness, camera, sound) and the player feelings it produces. Use the anchors in `digital-games-lens.md` so scores are comparable across games. A score without evidence is worthless — always say *why*.

**4. Place each present category on the Paidia ↔ Ludus axis.** Is the competition free-form (sandbox races, emergent rivalry) or codified (ranked ladder, ELO)? Is the make-believe improvised (sandbox role-play) or scripted (authored narrative)? Give one line per category.

**5. Read the combinations.** Identify the dominant pair and classify it using Caillois' table: fundamental (agon–alea, mimicry–ilinx), contingent (alea–ilinx, agon–mimicry) or "forbidden" (agon–ilinx, mimicry–alea). When a game *does* fuse a "forbidden" pair (very common in video games: racing games mix speed-vertigo with competition; TTRPG dice mix chance with role-play), do not just say Caillois was wrong — explain **how the design manages the tension** (e.g., vertigo is simulated through mimicry rather than physical, chance is framed as fate within the fiction, rolls are fudged). This is where the analysis becomes insightful.

**6. Layer the experience.** Different players and audiences live different mixes: the speedrunner (agon) vs. the role-player (mimicry) in the same game; the spectator's identification with a champion is mimicry. Name at least two player postures when relevant.

**7. Corruption and institutional spillover.** For each strong category, check the risk of play leaking into "real life": agon → toxicity, cheating culture, burnout, pay-to-win; alea → gambling-like monetisation (loot boxes, gacha), superstition; mimicry → over-identification, parasocial attachment, alienation; ilinx → compulsive sensation-seeking, motion sickness, addictive flow loops. Distinguish Caillois' own notion of corruption (the boundary between play and life collapses) from simple "bad design".

**8. Synthesis (and design levers if asked).** Give the game's Caillois signature in one sentence (e.g., "a ludus-heavy agôn–alea machine with a thin mimicry skin"). If the user is designing, suggest concrete levers to strengthen, rebalance or protect each category.

**9. Limits.** One or two lines on what the Caillois lens misses for this object (narrative meaning, social bonds, creation/expression, learning) and, if useful, which complementary lens helps (see critiques file).

## Output template (full analysis)

```
# [Game] through Caillois' lens

**Object analysed:** [game / mode / layer, platform, player posture]
**Caillois signature:** [one sentence]

## 1. Is it play? (the six criteria)
[short paragraph; flag the bent criteria]

## 2. The four impulses
| Category | Score /5 | Paidia ↔ Ludus | Key design evidence |
|---|---|---|---|
| Agôn | | | |
| Alea | | | |
| Mimicry | | | |
| Ilinx | | | |

[one paragraph per significant category, explaining the evidence and the player feeling]

## 3. Combinations
[dominant pair, its Caillois status, how "forbidden" tensions are handled]

## 4. Player postures
[2–3 postures and their personal mix]

## 5. Corruption risks
[per strong category]

## 6. Synthesis / design levers
## 7. Limits of the lens
```

Tables are fine here because the four-category comparison is genuinely tabular; keep the rest in prose. Offer the radar chart when comparing games.

## Comparative mode

When comparing several games, score them all with the same anchors, then compare signatures, show the radar chart, and discuss what each design *sacrifices* to get its mix (e.g., more alea levels the field for novices but weakens agonistic merit — Mario Kart's item system vs. a pure time-trial).

## Design mode

When the user is designing a game, run the workflow on the concept, then ask: which attitude is the *promise* of the game? Which category supports it, which competes with it? Suggest mechanics per category and warn about forbidden-pair friction and corruption risks (especially alea-based monetisation and its regulation).

## Pitfalls to avoid

- Reducing a game to one category. Caillois himself insisted most real games mix them.
- Confusing **alea** with any randomness: procedural generation that the player masters is often agôn material; alea is where the player *surrenders* the outcome to fate.
- Confusing **ilinx** with "action": ilinx is the pleasurable disturbance of perception and balance (speed, falling, spinning, sensory overload, losing oneself), not mere difficulty or intensity.
- Confusing **mimicry** with "has a story": mimicry is the player (or spectator) *playing at being another*, or making others believe it.
- Treating the combination table as dogma. Present it as Caillois' hypothesis and discuss counter-examples.
- Repeating errors from secondary summaries (see the "Common errors" section in `critiques-and-extensions.md`).
