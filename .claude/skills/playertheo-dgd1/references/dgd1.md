# DGD1 in detail

Working notes for analysis. The styles are design heuristics: use them to ask "who does this feature welcome, who does it repel?", not to sort real people into boxes.

## Contents
1. Origin and status
2. The four styles: mechanics that serve, mechanics that repel, warning signs
3. The Hardcore–Casual dimension
4. Bridges and tensions between styles
5. Relation to other models
6. Limits and critiques

---

## 1. Origin and status

- **Who:** Chris Bateman (International Hobo), with Richard Boon, in *21st Century Game Design* (Charles River Media, 2005). The survey behind it was run online by International Hobo.
- **What:** "Demographic Game Design" means designing for an audience described by play preferences instead of age or gender. DGD1 was the first model; it took Myers-Briggs typology as its base and grouped type preferences into four play-style clusters.
- **Afterwards:** lessons from DGD1 fed DGD2, built more explicitly on Keirsey's four temperaments, and then **BrainHex** (Nacke, Bateman & Mandryk), a neurobiologically framed typology with seven archetypes (Seeker, Survivor, Daredevil, Mastermind, Conqueror, Socialiser, Achiever). BrainHex keeps "Conqueror" as a name. Bateman later wrote critically about typologies in general (Bateman, Lowenhaupt & Nacke, DiGRA 2011).
- **Do not fabricate:** the exact Myers-Briggs letters for each style, survey sample sizes and percentages are in the book; if you do not have them from a source in this conversation, say so instead of guessing.

## 2. The four styles

### Conqueror (Type 1)
**Wants:** to win against a challenge that could beat them; the payoff is triumph after struggle. Often goal-driven, persistent through failure, sometimes competitive against other players.
**Serves:** demanding bosses and set pieces; skill-based execution; difficulty that can be raised (hard modes, challenge runs, Heat/Ascension systems); ranked play, leaderboards, speedrun support; clear win states and visible proof of mastery (titles, trophies tied to hard feats).
**Repels:** low difficulty with no opt-in challenge; rubber-banding that steals victories; rewards that come regardless of skill; pay-to-win; heavy hand-holding.
**Warning signs:** difficulty that is cheap (unfair, unreadable) rather than hard: Conquerors tolerate failure they can learn from, not failure they cannot explain.

### Manager (Type 2)
**Wants:** to master a process; understand the system completely and run it well. The pleasure is competence over time, planning, optimisation, logistics.
**Serves:** deep, consistent rules; transparent numbers or learnable systems; strategy and tactics with long-horizon consequences; economies, production chains, build orders, tech trees; the ability to plan without time pressure (pause, turn-based, slow pace); tools to measure efficiency.
**Repels:** randomness that overrides planning; hidden or changing rules; real-time pressure that punishes thinking; shallow systems that are "solved" quickly.
**Warning signs:** a dominant strategy (the system is mastered and dead); information hidden so the Manager cannot reason about it.

### Wanderer (Type 3)
**Wants:** fun and fresh experience at their own pace: to explore, play with toys, see what happens, be in a pleasant or striking world. Low tolerance for frustration that blocks the experience.
**Serves:** open spaces and optional content; low failure cost, quick retries, assist modes; sandbox toys and playful physics; variety and surprise; aesthetic pleasure (music, art, places); being able to stop and start easily.
**Repels:** hard gates on progress; long tutorials or menus before play; grind; punishing death or lost progress; content that demands genre literacy.
**Warning signs:** "go anywhere" with nothing worth finding; novelty that runs out after the first hours.

### Participant (Type 4)
**Wants:** emotional involvement. Two faces, often in the same player:
- **Story-facing:** characters to care about, a narrative to be part of, choices with emotional weight.
- **People-facing:** playing with or around others: co-op, party and couch play, guilds, sharing, spectating.
**Serves:** strong characters and companions; dialogue and relationships; co-op and drop-in multiplayer; social spaces, emotes, gifting; party-game rules that let different skill levels play together; community features.
**Repels:** solitary systems with no human or character presence; toxic competitive spaces; story that is skippable lore rather than lived drama; social play gated behind high skill.
**Warning signs:** social features bolted onto a solo design; story told only in cutscenes the play contradicts.

## 3. The Hardcore–Casual dimension

DGD1 treats hardcore versus casual as a separate axis from the four styles: any style can be played hardcore or casually.

Evidence for a position (0 = casual, 1 = hardcore):
- **Learning curve:** time before the player is competent; how much genre literacy is assumed.
- **Failure cost:** what is lost on failure (seconds vs. hours, permadeath, item loss).
- **Session shape:** can it be played in 5 minutes, or does it need 2-hour blocks?
- **Time investment:** hours to see the main content; grind; daily obligations.
- **Execution demand:** precision and speed required.
- **Options:** difficulty settings, assist modes, accessibility options. Say which configuration you rated; if modes span the axis, give the default and note the range.

Bateman's argument was that the industry over-served hardcore players and under-served a large casual audience. Treat this as a design argument, not a current market statistic.

## 4. Bridges and tensions

- **Conqueror + Manager** – strategy and competitive games (mastering the system in order to win). Typical hardcore bridge.
- **Manager + Wanderer** – sandbox builders and management sims played at one's own pace.
- **Wanderer + Participant** – story-rich exploration, cosy social games, party games.
- **Participant + Conqueror** – team competition, co-op raids, social status through skill.
- **Tension: Conqueror vs Wanderer** – difficulty that thrills one walls out the other. Classic fixes: optional difficulty, assist modes, side paths, scaling challenge.
- **Tension: Manager vs Wanderer/Participant** – opaque depth and numbers that reward Managers can read as homework to others.

## 5. Relation to other models

- **Bartle (1996)** – Achiever, Explorer, Socialiser, Killer, for MUDs. DGD1 is broader (all video games) and adds Hardcore–Casual. Rough correspondences only: Conqueror ↔ Achiever/Killer, Wanderer ↔ Explorer, Participant ↔ Socialiser; Manager has no clean Bartle equivalent.
- **Keirsey temperaments** – the basis of DGD2.
- **BrainHex** – DGD1's successor; seven archetypes, survey-based, also contested.
- **Quantic Foundry (Yee)** – factor-analysed motivations, not types; use when a measured motivation profile is wanted.
- **Lazzaro** – Conqueror ≈ Hard Fun, Wanderer ≈ Easy Fun, Participant ≈ People Fun; Manager sits between Hard and Serious Fun.

## 6. Limits and critiques

- **Myers-Briggs base:** MBTI's reliability and validity are widely criticised in psychology; a model built on it inherits that.
- **Types vs traits:** current player research favours continuous motivation scores over discrete types; one player blends styles and shifts between games and moods.
- **Age of the data:** a 2005 survey of mostly self-selected online respondents; markets (mobile, live service, streaming) have changed.
- **Author's own revision:** DGD1 was superseded by DGD2 and BrainHex, and Bateman later questioned typologies.
- **What it does not cover:** emotion moment to moment, monetisation ethics, technical quality, accessibility beyond difficulty. Mention them only where they change who the game welcomes.
