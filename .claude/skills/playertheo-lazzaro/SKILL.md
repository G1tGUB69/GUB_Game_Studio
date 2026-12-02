---
name: playertheo-lazzaro
description: "PlayerTheo-Lazzaro: analyse any video game through Nicole Lazzaro's Four Keys to Fun (Hard Fun, Easy Fun, Serious Fun / Altered States, People Fun). Use this skill whenever the user wants to analyse, review, critique, compare or design a video game in terms of player emotion, fun, engagement or player experience and mentions Lazzaro, the Four Keys, hard/easy/serious/people fun, fiero, or asks why a game is fun, what kind of fun it offers, or how to make it more fun, even if Lazzaro is not named. Also use it for game design documents, pitches or prototypes the user wants assessed for fun, and for comparing two or more games' emotional profiles."
argument-hint: "[game, mode or design doc] [vs another game]"
user-invocable: true
---

# PlayerTheo-Lazzaro

Analyse a video game (released, in development, or a design concept) through Nicole Lazzaro's **Four Keys to Fun**. The goal is an analysis that explains *which emotions* the game produces, *which mechanics* produce them, and *how the four keys work together*, so a designer, critic or player understands why the game feels the way it does.

## Background in brief

Lazzaro's research (XEODesign, 2004, "Why We Play Games: Four Keys to More Emotion Without Story") observed players' faces and behaviour and found four clusters of play emotion. Later talks renamed two of them, so mention both names the first time:

| Key | Also called | Core question | Signature emotions |
|---|---|---|---|
| Hard Fun | — | Can I beat this? | Fiero (triumph), frustration, challenge |
| Easy Fun | — | What happens if…? | Curiosity, wonder, surprise, awe |
| Serious Fun | Altered States | How does this change how I feel or what I value? | Relaxation, excitement, relief, focus, meaning |
| People Fun | The People Factor | Who am I playing with? | Amusement, schadenfreude, naches (pride in someone you helped), bonding |

Read `references/four-keys.md` for each key's full emotion list, typical mechanics, warning signs and the cross-key dynamics. Read it before the first analysis in a conversation; the details there are what make the analysis specific instead of generic.

## Workflow

1. **Pin down the game.** Identify the exact game and version/platform/mode if it matters (e.g. single-player campaign vs. multiplayer, base game vs. expansion). If the game is recent, obscure, or you are unsure of its mechanics, search the web first, because an analysis built on wrong mechanics is worthless. If the user supplied a design doc or description, analyse what is actually written and flag assumptions.
2. **Inventory the core loop.** Briefly list the moment-to-moment loop, the session loop and the long-term loop. Every later claim should point back to something concrete in these loops.
3. **Analyse each key in turn.** For each of the four keys:
   - Name the specific mechanics, systems, moments or content that produce it (concrete examples: a boss, a level, a system, a menu, a social feature).
   - Name the emotions it produces, using Lazzaro's vocabulary (fiero, curiosity, wonder, relaxation, schadenfreude, naches, etc.).
   - Rate its strength from 0 to 5 (scale below) and justify the number in one sentence.
   - Note friction: where the key misfires (e.g. Hard Fun tipping into frustration with no fiero payoff, Easy Fun that feels aimless).
4. **Map the interplay.** Lazzaro's central point is that the best-selling games deliver at least three of the four keys and players move between them. Describe how the game transitions between keys (e.g. exploration builds curiosity that sets up a hard boss, whose victory is shared with friends). Identify the dominant key and the emotional "rhythm" across a session.
5. **Read the player.** Say which kind of player the profile attracts and which it may lose, and why.
6. **Visualise.** Draw the Four Keys radar chart (see "Graphical representation").
7. **Recommend.** Give 2–4 design suggestions tied to the weakest keys or friction points, each naming a concrete change and the emotion it targets. For a released game frame these as "what a sequel/update could do"; for a design in progress, frame them as next steps. Skip this section only if the user clearly just wants analysis.

## Rating scale

- **0** – absent
- **1** – incidental; players might notice it occasionally
- **2** – present but secondary or underdeveloped
- **3** – a solid, intentional part of the experience
- **4** – a major pillar the game is known for
- **5** – genre-defining; the game is a reference point for this key

Ratings are judgement calls; always ground them in evidence and avoid giving everything a 4. A sharp, uneven profile is more informative than a flat one.

## Graphical representation (always include)

Every analysis includes a chart of the game's tendencies so the profile can be read at a glance. Place it directly after the profile line at the top of the analysis.

**What to draw:** a radar (spider) chart with the four keys as axes (Hard Fun, Easy Fun, Serious Fun, People Fun), plotted on the 0–5 rating scale. A radar suits this because the *shape* shows the game's tendencies: a lopsided shape means a specialist game, a broad shape means a game that serves many kinds of player. For comparisons, overlay every game on the same chart in different colours with a legend.

**Optional second visual, for full analyses:** a session-rhythm strip showing the order in which a typical session moves between keys (e.g. Easy → Hard → Serious → Easy), drawn as a row of coloured blocks sized by rough duration. Include it when the "How the keys interact" section describes a clear rhythm.

**How to draw it:** use the best option this environment offers, in this order:

1. **An inline visual tool** (e.g. a tool that renders SVG or HTML widgets in the chat): draw the radar as SVG with labelled axes, gridlines for each scale step, the values marked, a short title, and colours that read in light and dark mode. If the only chart tool available draws just bar, line or scatter charts, a bar chart with the same axes and values is acceptable.
2. **Code execution with file sharing**: write a spec JSON and run the bundled script (`scripts/radar.py` in this skill's folder), which needs no extra libraries:
   `python scripts/radar.py spec.json radar.svg`
   Then share the SVG with the user the way the environment shares files. The script also prints text bars you can paste into the reply.
3. **No visual tools at all**: put the text-bar version in a code block, in the same format the script prints:
```
Hard Fun     ██████░░░░  3/5
Easy Fun     ████████░░  4/5
Serious Fun  ████████░░  4/5
People Fun   ████░░░░░░  2/5
```

Spec format for the script:
```json
{"title": "...", "max": 5, "axes": [...], "series": [{"name": "Game", "values": [...]}]}
```

Under the chart, add one or two sentences reading the shape (which way it leans, what's missing). Don't repeat every number; the profile line already lists them. If the user asks for the analysis as a file, doc, deck or page, embed the chart there instead.

## Output format

Default to answering in the chat, using this structure (adapt length to the request: a quick question gets a compact version, a "full analysis" gets everything):

```
# PlayerTheo-Lazzaro: [Game title]

**Four Keys profile:** Hard [x]/5 · Easy [x]/5 · Serious [x]/5 · People [x]/5
**Dominant key:** [key], [one-line why]

[Four Keys radar chart + 1–2 sentences reading its shape]

## Core loop
[2–4 sentences]

## Hard Fun – [x]/5
[mechanics → emotions → friction]

## Easy Fun – [x]/5
...

## Serious Fun (Altered States) – [x]/5
...

## People Fun – [x]/5
...

## How the keys interact
[transitions, rhythm, which key carries the experience]

## Who it's for
[players attracted / players lost]

## Design recommendations
[2–4 concrete suggestions, each targeting an emotion]
```

If the user asks for a file, doc, deck or page, produce that format instead, keeping the same content and the chart.

## Comparing games

When comparing two or more games, give each a profile line, then one radar chart with every game overlaid, then a short comparison table of the four ratings, then discuss the meaningful differences (why one leans on Hard Fun and another on Easy Fun) rather than repeating four full analyses. Offer the full single-game breakdowns on request.

## Good practice

- Be specific. "Combat is challenging" is weak; "the parry window on Margit forces pattern learning, and the first clean kill delivers fiero" is strong.
- Use Lazzaro's emotion words, but explain unfamiliar ones (fiero, naches) briefly the first time.
- People Fun includes asynchronous and parasocial play: leaderboards, shared screenshots, streaming, couch co-op, community guides. Don't score it 0 just because a game is single-player; check whether it's played socially around the game.
- Serious Fun covers both the emotional state change (relaxing, zoning out, adrenaline) and value beyond the game (learning, practising a skill, meaning). Say which aspect applies.
- Be honest about limits: Lazzaro's model is about emotion, not narrative quality, monetisation ethics, or technical polish. Mention those only where they directly affect a key (e.g. a paywall blunting fiero).
- Present this as one lens among several; if another model (e.g. Bartle, MDA, SDT) would add something important, mention it in one line at most.
