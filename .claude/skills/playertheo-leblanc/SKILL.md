---
name: playertheo-leblanc
description: "PlayerTheo-LeBlanc: analyse any video game through the MDA Framework (Hunicke, LeBlanc & Zubek, 2004): Mechanics, Dynamics, Aesthetics, and the eight aesthetics of play (Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, Submission). Use this skill whenever the user wants to analyse, review, critique, compare, reverse-engineer or design a video game (or board game) in terms of its systems, rules, emergent behaviour or the experience it creates, and mentions MDA, mechanics/dynamics/aesthetics, LeBlanc, Hunicke, the eight kinds of fun, or asks how a game's rules produce its feel, even if MDA is not named. Also use it for game design documents, pitches or prototypes the user wants assessed, and for comparing games' aesthetic profiles."
argument-hint: "[game, mode or design doc] [vs another game]"
user-invocable: true
---

# PlayerTheo-LeBlanc

Analyse a video game (released, in development, or a design concept) through the **MDA Framework** by Robin Hunicke, Marc LeBlanc and Robert Zubek (2004, "MDA: A Formal Approach to Game Design and Game Research"). The value of MDA is causal: it explains *how* specific rules (Mechanics) produce run-time behaviour (Dynamics) that produces player emotions (Aesthetics). An MDA analysis that just lists features under three headings has missed the point; every claim should be part of a chain.

## The framework in brief

| Layer | What it is | Designer sees it | Player sees it |
|---|---|---|---|
| **Mechanics** | Rules, components, data and algorithms: actions, verbs, numbers, systems, level layouts, controls | First (they build it) | Last (they rarely notice it directly) |
| **Dynamics** | Run-time behaviour of the mechanics acting on player input and on each other: feedback loops, strategies, pacing, emergent play | Second | Second |
| **Aesthetics** | The emotional responses evoked in the player | Last (they can only influence it indirectly) | First (it's what they feel) |

**The eight aesthetics** (the paper says the list is not exhaustive):

1. **Sensation** – game as sense-pleasure
2. **Fantasy** – game as make-believe
3. **Narrative** – game as drama
4. **Challenge** – game as obstacle course
5. **Fellowship** – game as social framework
6. **Discovery** – game as uncharted territory
7. **Expression** – game as self-discovery
8. **Submission** – game as pastime

Read `references/mda.md` before the first analysis in a conversation. It holds each aesthetic's mechanics and dynamics patterns, warning signs, the paper's own examples, and the key analytical tools (feedback loops, aesthetic models). These details are what make the analysis specific.

## Workflow

1. **Pin down the game.** Identify the exact game and version/platform/mode (campaign vs. multiplayer, base game vs. DLC). If the game is recent, obscure, or you're unsure of its mechanics, search the web first, because MDA depends on getting the mechanics right. For a design doc, analyse what's written and flag assumptions.
2. **Start from the player's side (A → D → M).** Identify which aesthetics the game actually delivers, as a player would feel them. Classify each of the eight as Primary, Secondary, Minor or Absent.
3. **Trace the chains.** For each Primary and Secondary aesthetic, trace at least one concrete chain backwards and write it forwards:
   **Mechanic** (specific rule/system) → **Dynamic** (behaviour that emerges in play) → **Aesthetic** (what the player feels).
   Name the actual mechanic (e.g. "stamina drains on dodge and attack", not "combat system").
4. **Find the key dynamics.** Identify the 2–4 dynamics that define the game: feedback loops (positive/negative), core strategies, pacing patterns, emergent behaviours. Explain which mechanics create them and which aesthetics they serve.
5. **Diagnose friction.** Find places where mechanics produce dynamics that undermine the intended aesthetics (e.g. a positive feedback loop that decides a match early, killing Challenge; a fast-travel system that erodes Discovery). This is often the most valuable part of an MDA analysis.
6. **Visualise.** Draw the eight-aesthetic radar chart (see "Graphical representation").
7. **Recommend.** Give 2–4 design suggestions. In MDA, designers can only change Mechanics, so every recommendation must name a mechanic to change, the dynamic it should create, and the aesthetic it targets. For a released game, frame these as "what a sequel/update could do". Skip only if the user clearly wants analysis alone.

## Aesthetic tiers

- **Primary** – a core aesthetic goal; the game is built around it and players would name it
- **Secondary** – clearly intended and well supported, but not the main draw
- **Minor** – present incidentally or in a few moments
- **Absent** – not meaningfully delivered

Be discerning: most games have 2–3 Primary aesthetics. Marking everything Primary makes the analysis useless.

**Intensity score (for the chart):** also give each aesthetic a 0–5 score that stays inside its tier, so the chart shows finer tendencies than the tiers alone:

| Tier | Score |
|---|---|
| Primary | 4–5 (5 = the game is a reference point for it) |
| Secondary | 3 |
| Minor | 1–2 |
| Absent | 0 |

## Graphical representation (always include)

Every analysis includes a chart of the game's tendencies so the profile can be read at a glance. Place it directly after the profile line at the top of the analysis.

**What to draw:** a radar (spider) chart with the eight aesthetics as axes in the paper's order (Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, Submission), plotted by intensity score on a 0–5 scale (see "Aesthetic tiers"). A radar suits this because the *shape* shows the game's tendencies: a lopsided shape means a specialist game, a broad shape means a game that serves many kinds of player. For comparisons, overlay every game on the same chart in different colours with a legend.

**Optional second visual, for full analyses:** a Mechanics → Dynamics → Aesthetics flow diagram of the Primary chains: three columns, boxes for each mechanic, dynamic and aesthetic, arrows connecting them. This makes the causal story visible, and shows when one mechanic feeds several aesthetics. Draw it with an inline visual tool when available; skip it otherwise.

**How to draw it:** use the best option this environment offers, in this order:

1. **An inline visual tool** (e.g. a tool that renders SVG or HTML widgets in the chat): draw the radar as SVG with labelled axes, gridlines for each scale step, the values marked, a short title, and colours that read in light and dark mode. If the only chart tool available draws just bar, line or scatter charts, a bar chart with the same axes and values is acceptable.
2. **Code execution with file sharing**: write a spec JSON and run the bundled script (`scripts/radar.py` in this skill's folder), which needs no extra libraries:
   `python scripts/radar.py spec.json radar.svg`
   Then share the SVG with the user the way the environment shares files. The script also prints text bars you can paste into the reply.
3. **No visual tools at all**: put the text-bar version in a code block, in the same format the script prints:
```
Sensation   ██████░░░░  3/5
Fantasy     ████████░░  4/5
Narrative   ████████░░  4/5
Challenge   ██████░░░░  3/5
Fellowship  ██░░░░░░░░  1/5
Discovery   ██████████  5/5
Expression  ██░░░░░░░░  1/5
Submission  ████░░░░░░  2/5
```

Spec format for the script:
```json
{"title": "...", "max": 5, "axes": [...], "series": [{"name": "Game", "values": [...]}]}
```

Under the chart, add one or two sentences reading the shape (which way it leans, what's missing). Don't repeat every number; the profile line already lists them. If the user asks for the analysis as a file, doc, deck or page, embed the chart there instead.

## Output format

Default to answering in the chat with this structure, scaled to the request (a quick question gets a compact version; a "full analysis" gets everything):

```
# PlayerTheo-LeBlanc: [Game title]

**Aesthetic profile**
Primary: [..] · Secondary: [..] · Minor: [..] · Absent: [..]
Scores: Sensation [x] · Fantasy [x] · Narrative [x] · Challenge [x] · Fellowship [x] · Discovery [x] · Expression [x] · Submission [x] (0–5)

**In one line:** [what the game is "about" in MDA terms]

[Eight-aesthetic radar chart + 1–2 sentences reading its shape]

## Core mechanics
[the key verbs, rules and systems, briefly]

## Primary aesthetics
### [Aesthetic]
- Mechanic → Dynamic → Aesthetic chain(s)
- why it lands / where it frays

## Secondary aesthetics
[shorter chains for each]

## Minor and absent aesthetics
[a sentence each on why; absences can be deliberate design choices]

## Key dynamics
[2–4 defining dynamics: feedback loops, strategies, pacing, emergence]

## Friction: where mechanics fight the aesthetics
[diagnosis]

## Design recommendations
[2–4, each: change this mechanic → to create this dynamic → to strengthen this aesthetic]
```

If the user asks for a file, doc, deck or page, produce that format instead, keeping the same content and the charts.

## Comparing games

Give each game a profile line, then one radar chart with every game overlaid, then a comparison table of the eight aesthetics by tier and score, then discuss the mechanics that explain the differences (why one game's mechanics yield Challenge and another's yield Submission). Offer full single-game breakdowns on request.

## Good practice

- **Chains, not lists.** "Mechanic: enemies respawn when you rest → Dynamic: players weigh healing against re-clearing an area → Aesthetic: Challenge (tension in every decision)" is the unit of analysis.
- **Same mechanic, different aesthetics.** One mechanic often feeds several aesthetics; say so.
- **Distinguish intent from result.** Designers aim for aesthetics; players decide what they actually feel. Where reception differs from intent, point it out.
- **Submission is not an insult.** It means the game is a comfortable pastime (relaxing loops, low-stakes repetition), and it is a legitimate design goal.
- **Fellowship counts beyond multiplayer.** Shared community experience, asynchronous messages and co-op all count; say which kind.
- **Be honest about limits.** MDA covers systems and their emotional results; it's weaker on narrative craft, art direction, monetisation ethics and business context. Mention these only where they act through mechanics. If another lens (e.g. Lazzaro's Four Keys, SDT) would add something important, note it in one line at most.
