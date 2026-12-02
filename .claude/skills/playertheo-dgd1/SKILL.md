---
name: playertheo-dgd1
description: "PlayerTheo-DGD1: analyse any video game through Chris Bateman's DGD1 (Demographic Game Design 1) model of play styles from 21st Century Game Design (Bateman & Boon, 2005): the four styles Conqueror, Manager, Wanderer and Participant, plus the Hardcore-Casual dimension. Use this skill whenever the user wants to analyse, review, compare or design a video game in terms of its target audience, player types, play styles, demographic game design, hardcore vs casual appeal, or asks who a game is for and who it shuts out, and mentions DGD1, Bateman, International Hobo, Conqueror/Manager/Wanderer/Participant, even if DGD1 is not named. Also use it for game design documents, pitches or prototypes the user wants assessed for audience fit, and for comparing games' audience profiles."
argument-hint: "[game, mode or design doc] [vs another game]"
user-invocable: true
---

# PlayerTheo-DGD1

Analyse a video game (released, in development, or a design concept) through **DGD1**, the first Demographic Game Design model by Chris Bateman and International Hobo, published in *21st Century Game Design* (Chris Bateman & Richard Boon, Charles River Media, 2005). DGD1 asks a market question rather than an aesthetic one: **which kinds of player does this design serve, which does it shut out, and how hardcore is the play it demands?** An analysis that only labels the game "a Conqueror game" has missed the point; the value is in naming the features that welcome or repel each style.

Answer in the user's language. Keep the four style names in English (Conqueror, Manager, Wanderer, Participant) and translate the explanation around them.

## The model in brief

DGD1 grew out of a player survey run by International Hobo, built on Myers-Briggs typology: the authors grouped personality-type preferences into four clusters of play style. A second, independent dimension separates **Hardcore** from **Casual** play.

| Style | Core question | Plays for | Typical frustration |
|---|---|---|---|
| **Conqueror** (Type 1) | Can I beat it? | Victory over a real challenge, triumph (fiero), beating the game or other players | A game that is too easy, hand-holds, or hands out unearned rewards |
| **Manager** (Type 2) | Can I master how it works? | Mastery of a process: strategy, logistics, optimising a system, learning the rules completely | Arbitrary randomness, opaque rules, being rushed |
| **Wanderer** (Type 3) | Is this fun and new? | Enjoyment, new experiences, exploring, toys, a world to be in, at their own pace | Walls of difficulty, punishing failure, long tutorials, grind |
| **Participant** (Type 4) | Who am I with, and what does it mean? | Emotional involvement: story and characters, or playing with and around other people | Being alone with a system, flat characters, no-one to share it with |

| Dimension | Hardcore pole | Casual pole |
|---|---|---|
| **Hardcore–Casual** | Plays many games, invests time, tolerates and seeks difficulty, knows genre conventions | Plays few games or in short sessions, wants immediate enjoyment, low tolerance for frustration and steep learning |

Read `references/dgd1.md` before the first analysis in a conversation: it holds each style's mechanics, warning signs, the Hardcore–Casual reading, the relation to Bartle, Keirsey and BrainHex, and the model's limits. Read `references/sources.md` when you need to cite or recommend reading.

**Honesty about the source.** The Myers-Briggs type mapping behind each style is given in the book; do not invent letter codes from memory. If the user needs the exact mapping, say it is in *21st Century Game Design*, chapter on demographic game design, and offer to look it up if a web tool is available.

## Workflow

1. **Pin down the game.** Identify the exact game and version/platform/mode (campaign vs. multiplayer, difficulty settings, base game vs. expansion). If the game is recent, obscure, or you are unsure of its mechanics, search the web first. For a design doc, analyse what is written and flag assumptions.
2. **Inventory the play on offer.** List the core loop, the progression structure, the difficulty and failure model, and the social and narrative layers. Every later claim should point at one of these.
3. **Analyse each style in turn.** For each of the four styles:
   - Name the features that **serve** it (a boss, a ranked ladder, a tech tree, an open zone, a companion, a co-op mode).
   - Name the features that **repel** it (a difficulty spike, a timer, a random drop table, a 40-minute intro).
   - Rate its **appeal** from 0 to 5 (scale below) and justify the number in one sentence.
4. **Place it on Hardcore–Casual.** Give a position from 0 (fully casual) to 1 (fully hardcore), justified by session length, learning curve, failure cost, expected genre literacy and time investment. Note whether difficulty options or modes move it, and say which mode you rated.
5. **Find the audience shape.** Name the dominant style, the styles the game bridges (e.g. Manager + Conqueror strategy games), and the styles it leaves out. Bateman's practical argument was that the wider market is largely casual and spread across all the styles, so a narrow hardcore Conqueror profile is a deliberate niche bet, not a default.
6. **Visualise.** Draw the DGD1 radar with the Hardcore–Casual slider (see "Graphical representation").
7. **Recommend.** Give 2–4 design suggestions, each naming a concrete change, the style it would welcome, and what it might cost the current core audience (DGD1 is about trade-offs). For a released game, frame them as "what a sequel/update could do". Skip only if the user clearly wants analysis alone.

## Rating scale (appeal per style)

- **0** – actively repels this style
- **1** – little for them; incidental
- **2** – some support, but secondary or undercut by friction
- **3** – a solid, intentional part of the offer for this style
- **4** – a major reason this style plays the game
- **5** – a reference game for this style

Ground every number in evidence. A sharp profile is more useful than a flat one; few games score 4+ on more than two styles.

## Graphical representation (always include)

Every analysis includes a chart, placed directly after the profile line.

**What to draw:** a radar (spider) chart with the four styles as axes in the model's order (Conqueror, Manager, Wanderer, Participant) on the 0–5 appeal scale, and **under it a Hardcore ↔ Casual slider** with one marker per game. The radar shows who the game is for; the slider shows how much it asks of them. For comparisons, overlay every game in different colours with a legend, and put one marker per game on the slider.

**How to draw it:** use the best option this environment offers, in this order:

1. **An inline visual tool** (e.g. a tool that renders SVG or HTML widgets in the chat): draw the radar as SVG with labelled axes, gridlines per scale step, values marked, a short title, colours that read in light and dark mode, and the slider as a horizontal line with labelled poles under the radar.
2. **Code execution with file sharing**: write a spec JSON and run the bundled script (`scripts/radar.py` in this skill's folder), which needs no extra libraries:
   `python scripts/radar.py spec.json dgd1.svg`
   Then share the SVG the way the environment shares files. The script also prints text bars you can paste into the reply.
3. **No visual tools at all**: put the text version in a code block, in the format the script prints:
```
Conqueror    ██████████  5/5
Manager      ██████░░░░  3/5
Wanderer     ████░░░░░░  2/5
Participant  ██░░░░░░░░  1/5
Casual --------●-- Hardcore
```

Spec for the script:
```json
{"title": "Hades - DGD1", "max": 5,
 "axes": ["Conqueror", "Manager", "Wanderer", "Participant"],
 "series": [{"name": "Hades", "values": [5, 3, 2, 1]}],
 "sliders": [{"left": "Casual", "right": "Hardcore", "values": {"Hades": 0.75}}]}
```

Under the chart, add one or two sentences reading the shape (which style it leans to, who is left out, how demanding it is). If the user asks for a file, doc, deck or page, embed the chart there.

## Output format

Default to answering in the chat, scaled to the request (a quick question gets a compact version, a "full analysis" everything):

```
# PlayerTheo-DGD1: [Game title]

**DGD1 profile:** Conqueror [x]/5 · Manager [x]/5 · Wanderer [x]/5 · Participant [x]/5
**Hardcore–Casual:** [0.0–1.0] ([mode rated])
**Core audience:** [style(s)], [one-line why]

[DGD1 radar + slider + 1–2 sentences reading its shape]

## What's on offer
[core loop, progression, failure model, social/narrative layers, 2–4 sentences]

## Conqueror – [x]/5
[serves → repels → why the number]

## Manager – [x]/5
...

## Wanderer – [x]/5
...

## Participant – [x]/5
...

## Hardcore or casual?
[position, evidence, how modes/options move it]

## Audience shape
[dominant style, bridges, who is shut out, market reading]

## Design recommendations
[2–4: change → style welcomed → cost to the core audience]
```

## Comparing games

Give each game a profile line, then one radar with every game overlaid and one slider with a marker per game, then a short comparison table, then discuss the features that explain the differences. Offer full single-game breakdowns on request.

## Good practice

- **Features, not labels.** "Hades is a Conqueror game" is weak; "the Heat system lets Conquerors raise difficulty on their own terms, while God Mode keeps Wanderers from hitting a wall" is strong.
- **Repel is as important as serve.** DGD1 is most useful in showing what turns a style away; name the specific feature.
- **Casual is a mode, not a lesser player.** Many players are casual in one genre and hardcore in another. Rate the play the game demands, not the people.
- **Participant has two faces:** story and characters, and other people (co-op, party play, community). Say which one applies.
- **Be honest about limits.** DGD1 is a 2005 survey-based typology built on Myers-Briggs, whose psychometric validity is contested; Bateman himself moved on to DGD2 and BrainHex. Treat the styles as design heuristics, not measured audience segments, and never present the analysis as market data. If another lens (Quantic Foundry's motivation model, SDT, Lazzaro's Four Keys) would add something important, mention it in one line at most.
