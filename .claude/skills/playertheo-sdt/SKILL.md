---
name: playertheo-sdt
description: "PlayerTheo-SDT: analyse any video game through Self-Determination Theory (Deci & Ryan) as applied to games by Ryan, Rigby & Przybylski (2006) and the PENS model: the three basic psychological needs Competence, Autonomy and Relatedness, plus Presence/Immersion and Intuitive Controls, with need satisfaction weighed against need frustration. Use this skill whenever the user wants to analyse, review, compare or design a video game in terms of intrinsic motivation, player needs, why players keep playing or quit, healthy vs compulsive engagement, retention, or mentions SDT, self-determination, PENS, BANGS, competence, autonomy, relatedness, Ryan, Deci or Rigby, even if SDT is not named. Also use it for game design documents, pitches, prototypes or playtest notes the user wants assessed for motivation, and for comparing games' need profiles."
argument-hint: "[game, mode or design doc] [vs another game]"
user-invocable: true
---

# PlayerTheo-SDT

Analyse a video game (released, in development, or a design concept) through **Self-Determination Theory** (SDT), Edward Deci and Richard Ryan's theory of human motivation, as applied to games by Richard Ryan, Scott Rigby and Andrew Przybylski ("The Motivational Pull of Video Games", *Motivation and Emotion*, 2006) and in Rigby & Ryan's **PENS** (Player Experience of Need Satisfaction) model. SDT explains *why* play is motivating: games satisfy basic psychological needs, and the quality of that satisfaction predicts enjoyment, persistence and wellbeing. An SDT analysis is not a feature list; it traces how specific designs **satisfy or frustrate** each need, and whether the resulting motivation is intrinsic or controlled.

Answer in the user's language. Keep the need names in English the first time (Competence, Autonomy, Relatedness) with a translation if the user writes in another language.

## The model in brief

| Need | Satisfied when the player feels… | Frustrated when the player feels… |
|---|---|---|
| **Competence** | effective, growing in mastery, facing optimal challenge with clear, informative feedback | incompetent, confused, stuck, or bored by trivial tasks |
| **Autonomy** | volition: playing by choice, meaningful options, self-endorsed goals | pressured or controlled: forced paths, obligations, guilt, manipulative rewards |
| **Relatedness** | connected, cared for and caring: with other players or with characters | isolated, excluded, used, or exposed to hostility |

PENS adds two game-specific factors that support need satisfaction:

| Factor | Means |
|---|---|
| **Presence / Immersion** | feeling inside the game world: physical, emotional and narrative presence |
| **Intuitive Controls** | controls that become transparent, so the player acts on intentions rather than on the interface |

Read `references/sdt.md` before the first analysis in a conversation: it holds the mechanics that support and thwart each need, the satisfaction/frustration distinction (BANGS), the intrinsic-to-extrinsic motivation continuum, the link to obsessive play, and the model's limits. Read `references/sources.md` when citing.

## Workflow

1. **Pin down the game.** Identify the exact game and version/platform/mode (and monetisation model, since it often bears on Autonomy). If the game is recent, obscure, or you are unsure of its mechanics, search the web first. For a design doc or playtest notes, analyse what is written and flag assumptions.
2. **Inventory the loops.** Moment-to-moment, session and long-term loops, plus the reward and retention systems (dailies, streaks, battle passes, social obligations). Every later claim should point at one of these.
3. **Analyse each need and factor.** For Competence, Autonomy, Relatedness, Presence and Intuitive Controls:
   - Name the designs that **satisfy** it, as concrete features (a readable telegraph, a branching build, a co-op revive).
   - Name the designs that **frustrate** it (an unreadable spike, a forced tutorial, a toxic chat, a timer that guilts).
   - Score **satisfaction** 0–5 and **frustration** 0–5 (scale below), each justified in one sentence. Satisfaction and frustration are separate: a game can strongly satisfy and strongly frustrate the same need.
4. **Read the motivation quality.** Where does play sit on the SDT continuum, from intrinsic (played for itself) through identified and introjected (guilt, obligation) to external (rewards, fear of missing out)? Name the systems that pull it toward the controlled end. Flag risks of obsessive or compulsive engagement, where play continues because of frustrated needs elsewhere or controlling hooks rather than satisfaction.
5. **Visualise.** Draw the satisfaction radar with the frustration overlay (see "Graphical representation").
6. **Recommend.** Give 2–4 design suggestions, each naming a concrete change, the need it supports, and whether it raises satisfaction or lowers frustration. Prefer changes that strengthen intrinsic motivation over adding extrinsic rewards. For a released game, frame them as "what a sequel/update could do". Skip only if the user clearly wants analysis alone.

## Rating scales

**Satisfaction** (how well the game fulfils the need):
- **0** – absent · **1** – incidental · **2** – present but weak or inconsistent · **3** – solid, intentional · **4** – a major strength players would name · **5** – a reference game for this need

**Frustration** (how much the game actively thwarts the need):
- **0** – none · **1** – occasional, minor · **2** – noticeable in places · **3** – a recurring complaint · **4** – a defining problem · **5** – the need is systematically thwarted

Ground every number in evidence. Keep the two scores independent; do not compute one from the other.

## Graphical representation (always include)

Every analysis includes a chart, placed directly after the profile lines.

**What to draw:** a radar (spider) chart with five axes in this order: Competence, Autonomy, Relatedness, Presence, Intuitive Controls, on a 0–5 scale. Plot **need satisfaction** as a filled shape and **need frustration** as a second, dashed shape in a contrasting colour on the same axes. A healthy profile is a large satisfaction shape with a small frustration shape inside it; where frustration reaches past satisfaction, that need is the game's problem. For comparisons of several games, plot satisfaction only, one shape per game, and give frustration in a table.

**How to draw it:** use the best option this environment offers, in this order:

1. **An inline visual tool** (e.g. a tool that renders SVG or HTML widgets in the chat): draw the radar as SVG with labelled axes, gridlines per step, values marked, a short title, satisfaction filled and frustration dashed, a legend, and colours that read in light and dark mode.
2. **Code execution with file sharing**: write a spec JSON and run the bundled script (`scripts/radar.py` in this skill's folder), which needs no extra libraries:
   `python scripts/radar.py spec.json sdt.svg`
   Then share the SVG the way the environment shares files. The script also prints text bars you can paste into the reply.
3. **No visual tools at all**: put the text version in a code block, in the format the script prints:
```
Need satisfaction
Competence          ██████████  5/5
Autonomy            ██████░░░░  3/5
Relatedness         ████░░░░░░  2/5
Presence            ████████░░  4/5
Intuitive Controls  ████████░░  4/5

Need frustration
Competence          ████░░░░░░  2/5
Autonomy            ██████░░░░  3/5
...
```

Spec for the script (`"dashed": true` draws the frustration outline dashed):
```json
{"title": "Hades - SDT / PENS", "max": 5,
 "axes": ["Competence", "Autonomy", "Relatedness", "Presence", "Intuitive Controls"],
 "series": [
   {"name": "Need satisfaction", "values": [5, 4, 2, 4, 5]},
   {"name": "Need frustration", "values": [2, 1, 0, 1, 0], "dashed": true, "color": "#C2571A"}
 ]}
```

Under the chart, add one or two sentences reading the shape (which need carries the game, where frustration bites). If the user asks for a file, doc, deck or page, embed the chart there.

## Output format

Default to answering in the chat, scaled to the request:

```
# PlayerTheo-SDT: [Game title]

**Need satisfaction:** Competence [x] · Autonomy [x] · Relatedness [x] · Presence [x] · Controls [x] (0–5)
**Need frustration:** Competence [x] · Autonomy [x] · Relatedness [x] · Presence [x] · Controls [x] (0–5)
**Motivation quality:** [mostly intrinsic / mixed / mostly controlled], [one-line why]

[Radar: satisfaction vs frustration + 1–2 sentences reading the shape]

## Core loops and reward systems
[2–4 sentences]

## Competence – satisfaction [x] / frustration [x]
[satisfying designs → frustrating designs → why the numbers]

## Autonomy – …
## Relatedness – …
## Presence / Immersion – …
## Intuitive Controls – …

## Motivation quality
[continuum position, controlling hooks, obsessive-play risk]

## Who thrives, who burns out
[players whose needs it meets / players it frustrates]

## Design recommendations
[2–4: change → need supported → raises satisfaction or lowers frustration]
```

## Comparing games

Give each game its profile lines, then one radar with each game's satisfaction overlaid, then a table of satisfaction and frustration per need per game, then discuss the designs that explain the differences. Offer full single-game breakdowns on request.

## Good practice

- **Designs, not adjectives.** "Combat feels good" is weak; "every enemy attack has a readable wind-up and a death screen shows what hit you, so failure teaches (Competence)" is strong.
- **Choice is not Autonomy by itself.** Many options with no meaningful difference, or choices made under pressure (timers, FOMO, pay-gates), do not satisfy Autonomy. Autonomy is about volition, not option count.
- **Rewards can undermine.** Tangible, expected, contingent rewards can crowd out intrinsic motivation when they feel controlling; the same reward framed as informative feedback can support Competence. Say which way a reward system leans.
- **Relatedness counts beyond multiplayer:** NPC companions and characters who respond to the player can satisfy it, and so can community around a solo game. Say which.
- **Wellbeing, not just retention.** SDT separates healthy engagement (needs satisfied) from compulsive engagement (play driven by frustrated needs or controlling systems). Name it when you see it, without moralising.
- **Be honest about limits.** SDT and PENS describe motivational structure, not genre taste or moment-to-moment emotion; scores here are expert judgements, not PENS or BANGS questionnaire results, and must not be presented as measured data. If another lens (Quantic Foundry, Lazzaro, MDA) would add something important, mention it in one line at most.
