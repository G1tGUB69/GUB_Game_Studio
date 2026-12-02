# MDA Framework: reference detail

Source: Robin Hunicke, Marc LeBlanc, Robert Zubek, "MDA: A Formal Approach to Game Design and Game Research" (AAAI Workshop on Challenges in Game AI, 2004). Developed from the Game Design and Tuning Workshop at GDC (2001–2004).

## Contents
1. The three layers in more depth
2. The eight aesthetics: patterns and warning signs
3. Analytical tools from the paper
4. The paper's own examples
5. Known critiques and extensions

---

## 1. The three layers in more depth

**Mechanics:** the particular components of the game at the level of data representation and algorithms. Include: player verbs and controls, rules and win/loss conditions, numbers (damage, costs, timers, probabilities), economies, AI behaviour, level geometry, randomness, progression systems, information visibility.

**Dynamics:** the run-time behaviour of the mechanics acting on player inputs and each other's outputs over time. Include: feedback loops, dominant strategies, risk/reward decisions, pacing and tension curves, emergent behaviour, metagame, player-to-player interaction patterns, "snowballing", comeback potential, time pressure.

**Aesthetics:** the desirable emotional responses evoked in the player. The paper urges replacing vague words like "fun" and "gameplay" with a more directed vocabulary, which is what the eight aesthetics provide.

**Two perspectives:**
- *Designer:* Mechanics → Dynamics → Aesthetics. Designers directly control only mechanics.
- *Player:* Aesthetics → Dynamics → Mechanics. Players experience feelings first and rarely see the rules underneath.

Small changes in one layer can cascade into the others. The paper describes games as artefacts whose content is behaviour, not media, which is why tuning matters so much.

---

## 2. The eight aesthetics: patterns and warning signs

### Sensation: game as sense-pleasure
- **Mechanics:** audio-visual feedback, haptics, animation, hit-stop, screen shake, music synced to action, controller feel.
- **Dynamics:** satisfying moment-to-moment action loops, rhythm, flow of movement.
- **Warning signs:** feedback that is muddy, delayed or overwhelming; spectacle that obscures readable game information.
- **Examples:** Tetris Effect, Doom (2016), Rez, Hi-Fi Rush.

### Fantasy: game as make-believe
- **Mechanics:** player-character roles, world rules that support a premise, diegetic UI, role-specific abilities.
- **Dynamics:** players acting "in character", inhabiting a role, believing in the world's logic.
- **Warning signs:** ludonarrative dissonance (mechanics contradict the fantasy), immersion-breaking systems.
- **Examples:** Skyrim, Spider-Man, Flight Simulator.

### Narrative: game as drama
- **Mechanics:** scripted events, choice systems, branching, pacing structures, environmental storytelling.
- **Dynamics:** rising tension, revelations, player-driven story arcs, emergent stories from systems.
- **Warning signs:** cutscenes that interrupt play, choices with no consequences, pacing that stalls.
- **Examples:** The Last of Us, Disco Elysium, Crusader Kings (emergent narrative).

### Challenge: game as obstacle course
- **Mechanics:** difficulty, enemy design, puzzles, time limits, resource scarcity, failure states, ranking systems.
- **Dynamics:** skill mastery, learning loops, risk/reward decisions, tension and release.
- **Warning signs:** dominant strategies that trivialise play, positive feedback loops that decide outcomes early, unfair or unreadable failure.
- **Examples:** Dark Souls, Celeste, StarCraft, chess.

### Fellowship: game as social framework
- **Mechanics:** co-op, PvP, guilds, communication tools, shared goals, trading, asynchronous messages, spectating.
- **Dynamics:** teamwork, rivalry, social negotiation, community norms, shared stories.
- **Warning signs:** toxicity, skill gaps splitting groups, forced social mechanics.
- **Examples:** Charades, World of Warcraft, Among Us, It Takes Two.

### Discovery: game as uncharted territory
- **Mechanics:** open worlds, secrets, hidden systems, procedural generation, gated areas (Metroidvania), lore.
- **Dynamics:** exploration, experimentation, the "aha" of uncovering how something works.
- **Warning signs:** checklist exploration (map icons), hand-holding that removes uncertainty, empty spaces.
- **Examples:** Outer Wilds, Breath of the Wild, Hollow Knight, Minecraft.

### Expression: game as self-discovery
- **Mechanics:** character creation, building tools, playstyle variety, cosmetics, level editors, open-ended problem solving.
- **Dynamics:** players defining their own identity, goals or style; creating artefacts others can see.
- **Warning signs:** one optimal build, cosmetic systems with no meaningful choice, tools too clunky to use.
- **Examples:** The Sims, Minecraft, Super Mario Maker, Animal Crossing.

### Submission: game as pastime
- **Mechanics:** low-stakes repeatable loops, idle progression, daily routines, gentle reward schedules.
- **Dynamics:** relaxed, habitual play; "zoning out"; comfortable repetition.
- **Warning signs:** routine becoming obligation (fear of missing out, daily-login guilt), compulsion loops that feel exploitative.
- **Examples:** Stardew Valley, solitaire, Animal Crossing, Cookie Clicker.

---

## 3. Analytical tools from the paper

**Aesthetic models:** For each aesthetic goal, define what success and failure look like. The paper's example: Challenge in a game means players should feel tension; if a match is decided early, Challenge fails.

**Feedback loops (dynamic models):**
- *Positive feedback* rewards whoever is ahead ("the rich get richer"). It ends games decisively but can kill tension.
- *Negative feedback* helps whoever is behind (e.g. rubber-banding, Mario Kart's blue shell). It keeps games close but can feel unfair to leaders.

**Tuning:** iterate on mechanics while watching dynamics and aesthetics. Change one mechanic at a time and observe the knock-on effects.

---

## 4. The paper's own examples

- **Aesthetic profiles:**
  - Charades: Fellowship, Expression, Challenge
  - Quake: Challenge, Sensation, Competition, Fantasy
  - Final Fantasy: Fantasy, Narrative, Expression, Discovery, Challenge, Submission
  - The Sims: Discovery, Fantasy, Expression, Narrative
- **Monopoly:** the economy (mechanic) creates a positive feedback loop where the wealthy player gains more (dynamic). The game is decided long before it ends, so Challenge collapses (aesthetic). The paper suggests mechanic changes such as adding negative feedback (e.g. rewarding players who are behind) to keep tension alive.
- **Tag/hide-and-seek variants:** used to show how adding or changing a single rule (e.g. "safe bases", tracking hints) shifts dynamics and therefore aesthetics, such as raising Challenge or tension.

---

## 5. Known critiques and extensions

- **"Aesthetics" is a confusing name:** it means emotional response, not visual style. Clarify this in analyses for readers new to MDA.
- **The eight aesthetics aren't exhaustive.** The paper says so itself, and later writers have proposed extras (e.g. "Competition" appears in the paper's own Quake example).
- **Missing elements:** critics argue MDA underweights narrative craft, art, sound and technology. Jesse Schell's Elemental Tetrad (mechanics, story, aesthetics, technology) and the DDE framework (Design, Dynamics, Experience; Walk, Görlich & Barrett, 2017) are common extensions.
- **Designer-centric:** MDA suits systems-heavy games best. For linear narrative games, note where it explains less.
