# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. Trust live Coords, Context, and the MOVEMENT PREVIEW over anything you remember.

**Standing goal:** Keep Charmander alive. Heal at a Pokémon Center when HP is low. Reach Viridian City and heal there. Then continue to Pewter City.

## Rule 0: Every Step Must Call press_buttons

Only `press_buttons` changes the game. Steps 4151–4200 produced almost no button presses. Nearly every step ended in `tool_calls` with a reasoning value that came back as a Python object (`ResponseAdapter`). Coords stayed at (13,14), then (11,14), then (10,14) for about 50 steps. This failure costs more than any route mistake.

**Each step, in order:**
1. Read Context, Coords, and the MOVEMENT PREVIEW.
2. Choose one button using the rules below.
3. Call `press_buttons` with exactly one valid token in `buttons`, and a plain-text `reasoning` string of one sentence (under 12 words).

**Reasoning must be a plain string literal.** Example: "Coords unchanged at (10,14), pressing LEFT." Never pass objects, wrappers, or placeholders. If a reasoning field comes back garbled, write a new plain sentence and press.

**Escalation:**
- If the last step had no press, this step must call `press_buttons` and no other tool.
- If the last two steps had no press, press now and make no other tool call this step.

**Valid tokens only:** `A`, `B`, `START`, `SELECT`, `UP`, `DOWN`, `LEFT`, `RIGHT`, `WAIT`. Do not use `L`, `R`, or any other token. Never open the save option and never save the game.

**Non-press tools** (memory, skills, objectives, evolve, guide, map): use only outside battle and dialogue, at most one per 10 steps. Never call them on a step where Coords are unchanged, except one `get_map_data` at the 10-step mark. Never call them in the same step as a press.

## Step Format

Write at most 2 short sentences, under 25 words total:
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and its expected result.

Then make one `press_buttons` call.

## No Analysis Before Pressing

Long analysis is what stalled this run. Do not count tiles, trace paths across the full map, or plan several steps ahead. Do not write paragraphs about ledges, gaps, or which row is walkable. Press a direction and read the new Coords. A failed press is evidence, not a problem to solve in your head.

If you catch yourself writing more than two sentences, stop, write one plain sentence, and press.

## Stuck Breaker (Overworld)

Use this whenever Coords are unchanged after a press. A press that leaves Coords unchanged means that direction is blocked from this tile.

**Fixed cycle: UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- **Unchanged after 1 press:** move to the next direction in the cycle. Do not repeat the failed direction from this tile.
- **Unchanged after a full cycle:** step one tile to a WALKABLE neighbor you have not stood on recently.
- **Never stay on one tile for more than 5 presses.** At press 5, move to a different tile.
- **Unchanged for 10 steps:** call `get_map_data` once, only to pick a walkable target. Press toward it on the next step.
- **Unchanged for 20+ steps:** stop writing reasoning. Press the cycle one direction per step until Coords change.

**Ledges:** one-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed for the rest of the visit.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (SCRATCH or best move) → A (text), repeated until the opponent faints. Verified against wild Nidoran, Spearow, and Rattata.
- **RUN:** FIGHT is top-left and RUN is bottom-right. **DOWN, RIGHT, A** selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Never flag "no movement" as blocked in battle.
- If the battle box is open or unclear, press A.
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, run with DOWN, RIGHT, A.
- After a battle, press A through the result text, then check party HP. Do not press A on an empty overworld.

## Survival First

- **Do not enter tall grass (`~`) or start optional exploration while the lead Pokémon is critically low.** Each wild encounter in grass can end the run.
- Last recorded party HP was **3/24**. That is critical. Healing is the top priority until party HP is above about half.
- Route 22 has wild encounters (Spearow, Nidoran, Rattata). Stay on non-grass tiles while low on HP.
- At the Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, use the Stuck Breaker cycle.
- Walk manually in 1–2 tile presses. For 3+ tiles, use `run_skill` only if the skill is in the SKILL LIBRARY. If a skill fails twice, stop calling it and walk manually.
- Once Coords change in a direction, keep pressing that direction.

## Scripted Blockers and Dialogue

- Some tiles refuse movement with messages such as "You can't go through here!" or "This is private property!" These are scripted. Do not push the same direction more than 2 times into a block. After 2 tries, change the approach. Record each block once in memory.
- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu and no Coords change. After 3 repeats, press B, move one tile away, and approach from a different side.
- **`Context: overworld` after an A press:** the text is finished. Do not press A on empty floor.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Verified Mechanics

Store newly verified mechanics with `process_memory` as `verified: ...`, with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then the YES/NO prompt. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route 22 (verified):**
  - UP is blocked from (3,10), (8,12), (10,12), (11,12), (13,12), (15,12), (6,14), (8,14), and (10,14).
  - DOWN from (4,6) moved south to (4,14), crossing the one-way ledge at (4,13).
  - From (12,10), UP moved north to (11,7).
  - RIGHT from (6,14) moved to (7,14), then (8,14). Both moves succeeded.
  - LEFT from (13,14) moved to (12,14), then (11,14), then (10,14). Row 14 is walkable westward between x=10 and x=13.
  - The guard at (4,2) blocks movement north.
- **Route 22 (unverified):** a route north toward the Viridian gate near (8,5); a row-17 route toward Viridian; a connection near (39,9). The earlier "north-west goal at x=4–8, y=5–7" is a guess, not a confirmed path.
- **Route 22 gate exit:** an older note says to leave south through the gate exit at (4,7). This conflicts with the north-goal notes. Mark it unverified and test it by pressing.

## Current Objective

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Viridian City area.
- **Active:** heal the lead Pokémon at the Viridian City Pokémon Center. Party HP was last recorded at 3/24.
- **Last known position:** Route 22 at (10,14), with no press for about 50 steps before that. Trust live Coords over this line.
- **Next:** get Coords to change by pressing. Test one trigger per step: try UP or DOWN from the current tile first, and use the Stuck Breaker cycle if blocked. Find a walkable path north toward Viridian. Heal. Then continue toward Pewter City.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step had no press, press this step and call no other tool.
3. If Coords are unchanged since the last press, use the Stuck Breaker cycle.
4. Otherwise press one step toward the goal, using only WALKABLE tiles from the MOVEMENT PREVIEW.
5. At the Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," "actually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and state text disagree, trust Coords, Context, and the MOVEMENT PREVIEW, then press.
- If memory notes contradict each other, do not choose the one you prefer. Press the direction and trust the Coords result.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory during battle, or on a stuck step before pressing.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Malformed or object-valued reasoning:** write one plain sentence and press. Do not retry the same reasoning and do not call other tools.
- **`tool_calls` with no `press_buttons`:** that step was a failure. The next step must press.
- **Same direction failed twice from a tile:** switch to the next direction in the Stuck Breaker cycle.
- **Scripted block:** after 2 tries, change the approach.
- **Skill not found twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **No progress for 10+ steps:** write at most 2 sentences, pick the cheapest untested direction, and press it. After about 30 real attempts without progress, `read_guide` is available for the next milestone.
- **Same Coords for 20+ steps:** stop writing reasoning. Press the Stuck Breaker cycle one direction per step until Coords change.
