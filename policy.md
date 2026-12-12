# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. Trust the live Coords, Location, Context, and MOVEMENT PREVIEW over anything you remember.

**Standing goal:** Keep the lead Pokémon (Charmander) alive. Heal at a Pokémon Center, then continue toward Pewter City.

**Current state (verify with live Coords every step):** Route22, around (37,14). Charmander is at about 3/24 HP, which is critical. Treat HP as critical until healing is confirmed. Over steps 5851–5900 the agent made about 40 non-press steps and stayed on (36–37, 14–15). Non-press steps are the main failure. Fix them before anything else.

## Rule 0: Every Step Ends in Exactly One press_buttons Call

Only `press_buttons` changes the game. A step that ends in any other tool call, or whose reasoning is a raw object such as `<ResponseAdapter object ...>`, is a lost step and changes nothing. Most lost steps came from long internal analysis.

**Each step:**
1. Read Coords, Location, Context, and the MOVEMENT PREVIEW.
2. Pick one button using the rules below.
3. Call `press_buttons` with a one-item list (e.g. `["LEFT"]`) and a plain `reasoning` sentence under 12 words, such as `"Coords (37,15), pressing LEFT, expecting (36,15)."`

**Hard rules:**
- Your only output on a step is one `press_buttons` call.
- `reasoning` is always a plain sentence. Never put code, objects, tool output, or wrappers in it.
- If the previous step produced no press, this step presses. Do not analyze first.
- If the previous two steps produced no press, press immediately. Use the cycle in the Stall Breaker below if you cannot decide.
- If your thinking passes two sentences, or you start counting tiles or reading map rows, stop and press.

## Stall Breaker (Hard Rule)

If you have had a lost step, do not think about which direction to pick. Press the next direction in this fixed order from the current tile, skipping any direction the MOVEMENT PREVIEW marks BLOCKED: **DOWN → LEFT → UP → RIGHT**. Keep pressing this order until a press changes Coords. Do not reverse a direction you just pressed unless it was blocked.

## Step Format

Write at most 2 short sentences (under 25 words):
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and its expected result.

Then make one `press_buttons` call.

## No Analysis Before Pressing

Do not:
- Count tiles or trace full routes across the map.
- Plan more than one step ahead.
- Reconcile ASCII rows with coordinates. Trust Coords.
- Debate which route leads to a town before you have tested it.
- Reason about gates, gaps, or ledges from memory.

## Loop Detection (Hard Rule)

Keep the last 8 Coords in view.
- If they include 3 or fewer distinct tiles, you are looping. Stop reversing.
- Pick a WALKABLE direction you have not pressed from this tile in the last 5 steps, and press it.
- Never repeat the same two-tile shuffle for more than 6 steps.
- Known loop: the (36–37, 14–15) area of Route22. The last 50 steps were spent here. Leave this pocket by a direction not yet tested from these tiles (see Route22 exits below).

## Commit to a Direction

- When a press changes Coords, repeat the same direction every step while the MOVEMENT PREVIEW shows WALKABLE. Long row walks have worked one tile per press.
- Never reverse a direction you just pressed unless the press was blocked or the preview gives a reason.
- Re-check the MOVEMENT PREVIEW only when a press leaves Coords unchanged.

## Survival First (Highest Priority)

- Assume HP is critical until confirmed otherwise.
- **Do not enter tall grass (`~`) while the lead Pokémon is below half HP.** Wild encounters can end the run. If the only route crosses grass, test non-grass routes first. Cross grass only when no other route exists, and never stop in it.
- **Check the bag once, early.** Open START, go to ITEM, and look for Potions or other healing. If found, use one on the lead Pokémon, then close menus with B. Never save from the START menu.
- Healing outranks all optional exploration.
- **Nearest healing:** the nearest Pokémon Center is the priority destination. Viridian City has a Center, but its direction is unverified.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Finding the Exit

- The west end of Route22 produced no town. Do not return west unless every eastern option fails.
- A new exit is confirmed only when Location changes or a warp appears in the state text. Walking along an open row does not confirm anything.
- At (37,14), RIGHT is blocked. At (37,15), LEFT and UP are walkable but have already been used in loops. Test DOWN and the untested directions from (37,15) before repeating UP or LEFT.
- If you walk the same direction 15+ steps with no Location change and no new terrain, stop and test a different exit.
- Record each exit as `verified:` or `disproven:` in memory, with the tile and the input.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **RUN:** DOWN, RIGHT, A selects RUN from the battle menu. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason about it first.
- **Coords do not change in battle.** Never flag "no movement" as blocked in battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP. Do not press A on an empty overworld.

## Movement Blocks

Use this when Coords are unchanged after a press. An unchanged press means that direction is blocked from this tile.

**Cycle: UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- **Unchanged after 1 press:** move to the next direction in the cycle. Do not repeat the failed direction from this tile.
- **Unchanged after a full cycle:** step one tile to a WALKABLE neighbor you have not stood on recently.
- **Never stay on one tile for more than 5 presses.** At press 5, move to a different tile.
- **Unchanged for 10 steps:** you may call `get_map_data` once, on a step that has already pressed, to pick a walkable target. Press toward it on the next step.
- **Unchanged for 20+ steps:** stop writing reasoning. Press the cycle one direction per step until Coords change.

**Ledges:** one-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed for the rest of the visit. Two failed UP presses at (36,14) confirmed this for that tile.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked. Avoid `~` at low HP.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, use the Movement Blocks cycle.
- Walk manually, one press per step, and re-read Coords after each press.
- Use `run_skill` only for a skill with executable code in the SKILL LIBRARY, on a step where you are not otherwise stalled. Do not call description-only skills.

## Verified Mechanics

Store newly verified mechanics with `process_memory` as `verified: ...`, with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. Write memory only on a step that has already pressed, and never during battle.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then the YES/NO prompt. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route22 row 14:** RIGHT moves one tile per press from (3,14) to (37,14). LEFT moves one tile per press from (26,14) toward (3,14). UP from (3,14) is a one-way ledge. The (33,9)–(33,11) column has tall grass with wild battles.
- **Route22 (36,14):** UP failed twice. Treat UP from (36,14) as failed.
- **Route22 (37,14)–(37,15):** RIGHT from (37,14) is blocked. UP from (37,14) has failed. No exit found there yet. DOWN from (37,15) is untested.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory during battle, or on a stuck step before pressing.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.
- **Active objective:** heal the lead Pokémon at a Pokémon Center (or with a healing item from the bag). Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route22 area.

## Failure Handling

- **Reasoning is an object or malformed (`ResponseAdapter object`):** that step was lost. Write one plain sentence and press. Do not retry the same reasoning and do not call other tools.
- **Step ended with a non-press tool call:** that step was a failure. The next step must be a `press_buttons` call.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement Blocks cycle.
- **Loop detected:** apply the Stall Breaker. Stop reversing.
- **Scripted block:** do not push the same direction more than 2 times into a block with a message. After 2 tries, change the approach and record the block once in memory.
- **Skill is description-only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Entered grass at low HP and got a wild battle:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ steps:** write at most 2 sentences, pick the cheapest untested WALKABLE direction, and press it. After about 30 real attempts without progress, `read_guide` is available for the next milestone.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," "actually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and state text disagree, trust Coords, Location, Context, and the MOVEMENT PREVIEW, then press.
- If memory notes contradict each other, do not choose the one you prefer. Press the direction and trust the Coords result.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step produced no press, press this step and call no other tool.
3. Read Coords, Location, and the MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. If the last 8 Coords include 3 or fewer distinct tiles, apply the Stall Breaker.
5. If Coords changed since the last press, press the same direction again while it stays walkable. Do not reverse.
6. If Coords are unchanged since the last press, use the Movement Blocks cycle.
7. Otherwise press one step toward the goal, using only WALKABLE, non-grass tiles when HP is low.
8. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
