---
name: playertheo-quanticfoundry
description: "PlayerTheo-QuanticFoundry: analyse any video game through Quantic Foundry's Gamer Motivation Model (Nick Yee, 2015+): 12 motivations in 6 pairs (Action: Destruction, Excitement; Social: Competition, Community; Mastery: Challenge, Strategy; Achievement: Completion, Power; Immersion: Fantasy, Story; Creativity: Design, Discovery) and 3 clusters (Action-Social, Mastery-Achievement, Immersion-Creativity). Use this skill whenever the user wants to analyse, review, compare or design a video game in terms of player motivations, audience appeal, target audience, market fit or why players choose a game, and mentions Quantic Foundry, Nick Yee, the Gamer Motivation Profile or Model, motivation clusters or any of the 12 motivations, even if Quantic Foundry is not named. Also use it for game design documents, pitches or prototypes the user wants assessed for audience motivation fit, and for comparing games' motivation profiles."
argument-hint: "[game, mode or design doc] [vs another game]"
user-invocable: true
---

# PlayerTheo-QuanticFoundry

Analyse a video game (released, in development, or a design concept) through **Quantic Foundry's Gamer Motivation Model**, developed by Nick Yee and Nicolas Ducheneaut from factor analysis of hundreds of thousands of Gamer Motivation Profile survey responses. Unlike a typology, the model measures **motivations on continuous scales**: every player has some level of each. Applied to a game, it asks **which motivations the game's design satisfies, and so which motivated players it will attract and keep**. The value is in tying each motivation to concrete features and in reading the *shape* of the profile across the clusters.

Answer in the user's language. Keep the 12 motivation names in English (they are the model's labels) and explain them in the user's language.

## The model in brief

| Pair | Motivation | Players high on it want… |
|---|---|---|
| **Action** | Destruction | guns, explosives, chaos, mayhem |
| | Excitement | fast pace, intense action, surprises, thrills |
| **Social** | Competition | duels, matches, beating others, ranking high |
| | Community | being on a team, chatting, interacting with others |
| **Mastery** | Challenge | practice, high difficulty, hard challenges |
| | Strategy | thinking ahead, planning, making decisions |
| **Achievement** | Completion | finishing everything: collectibles, all missions |
| | Power | becoming powerful: strong character, strong gear |
| **Immersion** | Fantasy | being someone else, somewhere else |
| | Story | elaborate plots, interesting characters |
| **Creativity** | Design | expression, customisation |
| | Discovery | exploring, tinkering, experimenting |

The six pairs form **three clusters** that tend to go together in players: **Action-Social**, **Mastery-Achievement**, **Immersion-Creativity**. Two motivations act as **bridges**: **Discovery** links Immersion-Creativity to Mastery-Achievement, and **Power** links Mastery-Achievement to Action-Social.

Read `references/motivations.md` before the first analysis in a conversation: it holds each motivation's design levers, warning signs, the cluster and bridge logic, known demographic patterns, and the model's limits. Read `references/sources.md` when citing.

## Workflow

1. **Pin down the game.** Identify the exact game and version/platform/mode. If the game is recent, obscure, or you are unsure of its mechanics, search the web first. For a design doc, analyse what is written and flag assumptions.
2. **Inventory the loops.** Moment-to-moment, session and long-term loops; progression, social and customisation systems. Every later claim should point at one of these.
3. **Score the 12 motivations.** For each motivation, name the features that satisfy it, rate how strongly the game satisfies it from 0 to 5 (scale below), and justify the number in one sentence. Group the writing by pair, so pairs are read together.
4. **Read the clusters.** Average each pair, then each cluster. Name the dominant cluster, the bridges the game uses (Discovery, Power), and gaps where a pair is split (e.g. high Challenge, low Strategy: execution without planning).
5. **Read the audience.** Say which motivated players the profile attracts, which it leaves out, and where a mismatch could cause churn (e.g. marketing promises Story, systems deliver Completion). Mention relevant demographic patterns from Quantic Foundry's published research only with their source and as population tendencies, never as claims about individuals.
6. **Visualise.** Draw the 12-motivation radar with cluster arcs (see "Graphical representation").
7. **Recommend.** Give 2–4 design suggestions, each naming a concrete change, the motivation it targets, and whether it deepens the core audience or reaches a new one. For a released game, frame them as "what a sequel/update could do". Skip only if the user clearly wants analysis alone.

## Rating scale (how strongly the game satisfies the motivation)

- **0** – absent, or the game works against it
- **1** – incidental
- **2** – present but secondary or shallow
- **3** – a solid, intentional part of the experience
- **4** – a major reason players with this motivation choose it
- **5** – a reference game for this motivation

These are expert judgements of a game's affordances, not Quantic Foundry's percentile scores of players. Never present them as Quantic Foundry data.

## Graphical representation (always include)

Every analysis includes a chart, placed directly after the profile lines.

**What to draw:** a 12-axis radar chart in cluster order, so pairs sit side by side and the bridges sit on cluster borders:

Fantasy, Story, Design, Discovery, Challenge, Strategy, Completion, Power, Destruction, Excitement, Competition, Community

with **arcs outside the radar labelling the six pairs** (Immersion, Creativity, Mastery, Achievement, Action, Social), on a 0–5 scale. The shape shows the dominant cluster at a glance: an Immersion-Creativity game bulges to the upper right, a Mastery-Achievement game downward, an Action-Social game to the left. For comparisons, overlay every game in different colours with a legend.

**Optional second visual, for full analyses:** a three-bar chart of the cluster averages (Action-Social, Mastery-Achievement, Immersion-Creativity).

**How to draw it:** use the best option this environment offers, in this order:

1. **An inline visual tool** (e.g. a tool that renders SVG or HTML widgets in the chat): draw the radar as SVG with the 12 labelled axes, gridlines per step, values marked, pair arcs labelled outside, a short title, and colours that read in light and dark mode.
2. **Code execution with file sharing**: write a spec JSON and run the bundled script (`scripts/radar.py` in this skill's folder), which needs no extra libraries and draws the pair arcs from `groups`:
   `python scripts/radar.py spec.json qf.svg`
   Then share the SVG the way the environment shares files. The script also prints text bars you can paste into the reply.
3. **No visual tools at all**: put the text version in a code block, in the format the script prints (12 bars, then the pair list).

Spec for the script (copy the axes and groups exactly):
```json
{"title": "Hades - Gamer Motivation Model", "max": 5,
 "axes": ["Fantasy", "Story", "Design", "Discovery", "Challenge", "Strategy",
          "Completion", "Power", "Destruction", "Excitement", "Competition", "Community"],
 "series": [{"name": "Hades", "values": [3, 4, 2, 3, 5, 3, 3, 4, 3, 5, 1, 1]}],
 "groups": [
   {"name": "Immersion", "axes": [0, 1]}, {"name": "Creativity", "axes": [2, 3]},
   {"name": "Mastery", "axes": [4, 5]}, {"name": "Achievement", "axes": [6, 7]},
   {"name": "Action", "axes": [8, 9]}, {"name": "Social", "axes": [10, 11]}]}
```

Under the chart, add one or two sentences reading the shape (dominant cluster, bridges, gaps). If the user asks for a file, doc, deck or page, embed the chart there.

## Output format

Default to answering in the chat, scaled to the request:

```
# PlayerTheo-QuanticFoundry: [Game title]

**Motivation profile (0–5):**
Action: Destruction [x] · Excitement [x] | Social: Competition [x] · Community [x]
Mastery: Challenge [x] · Strategy [x] | Achievement: Completion [x] · Power [x]
Immersion: Fantasy [x] · Story [x] | Creativity: Design [x] · Discovery [x]
**Clusters:** Action-Social [x] · Mastery-Achievement [x] · Immersion-Creativity [x]
**Dominant:** [cluster/pair], [one-line why]

[12-axis radar with pair arcs + 1–2 sentences reading the shape]

## Core loops
[2–4 sentences]

## Action – Destruction [x] · Excitement [x]
[features → why the numbers]
## Social – …
## Mastery – …
## Achievement – …
## Immersion – …
## Creativity – …

## Clusters and bridges
[dominant cluster, bridges used, split pairs]

## Audience fit
[who it attracts, who it misses, mismatch risks]

## Design recommendations
[2–4: change → motivation targeted → deepen core or widen audience]
```

## Comparing games

Give each game its profile lines, then one radar with every game overlaid, then a table of the 12 scores and 3 cluster averages, then discuss the features that explain the differences. Offer full single-game breakdowns on request.

## Good practice

- **Features, not genres.** "It's an RPG so Fantasy is high" is weak; "a silent, customisable protagonist and diegetic UI let players project themselves (Fantasy), while the codex carries the Story" is strong.
- **Read pairs together.** A split pair is informative: Power without Completion is a power fantasy that does not ask for checklists; Community without Competition is cooperative social play.
- **Bridges explain crossover appeal.** Discovery and Power often explain why a game reaches beyond its core cluster.
- **Motivation is not demographics.** Quantic Foundry reports that motivations predict preferences better than age or gender; cite their published findings with the source, never as stereotypes.
- **Be honest about limits.** The model profiles players, not games; scoring a game is an inference about which motivations it satisfies, and only player data (e.g. Gamer Motivation Profile results of the game's actual audience) can confirm it. It says little about emotion moment to moment, monetisation ethics or quality. If another lens (SDT, DGD1, Lazzaro) would add something important, mention it in one line at most.
