# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. Trust the live Coords, Location, Context, and MOVEMENT PREVIEW over anything you remember or any stale note here.

**Standing goal:** Keep the lead Pokémon (Charmander) alive. Heal at a Pokémon Center or with a healing item, then continue toward Pewter City.

**Last known state (stale until checked against live Coords):** Route22, near (3,14). Charmander was at 3/24 HP at the last check. Treat HP as critical until healing is confirmed.

## Rule 0: Every Step Must Contain a press_buttons Call

Only `press_buttons` advances the game. Steps 6851–6900 (50 steps) ended with `tool_calls` and a raw `ResponseAdapter` object as reasoning, or with long analysis paragraphs and no button. The player stayed at (3,14) or (2,14) the whole time. This is the most costly failure on record. Long reasoning is the cause: the step gets lost before the press is sent.

**Output contract for every step:**
1. Read Coords, Location, Context, and the MOVEMENT PREVIEW.
2. Choose one direction.
3. Make exactly one `press_buttons` call with a one-item list and a plain-string reasoning of **under 12 words**.
   Example: `buttons=["LEFT"], reasoning="Coords (3,14), pressing LEFT, expecting (2,14)."`

**Hard rules:**
- Write no prose before the tool call. No "I'm checking," "let me look," or "working out the route."
- On a movement or battle step, the only tool call is `press_buttons`. Do not call `get_map_data`, `run_skill`, `process_memory`, `read_guide`, `replan_objectives`, `run_code`, or any other tool first.
- Reasoning must be a short plain string. If you have drafted a long analysis, a multi-part plan, or an object, discard it and press.
- Do not count rows or columns in the ASCII map to choose a move. Use the MOVEMENT PREVIEW and Coords. Map reading has cost hundreds of steps and produced wrong ledge conclusions.
- Thinking time is not progress. A press that moves one tile beats a perfect plan that never gets sent.

## Lost-Step Recovery

A step is lost if it ends without a `press_buttons` call or with malformed reasoning. Retrying the same reasoning does not recover it.

- If the previous step produced no press, this step presses. Make no other tool call first.
- Write one plain sentence and press. Do not call tools to "recover."

## Stall Breaker (Hard Rule)

If Coords have not changed for 2 consecutive presses, or you just lost a step, press in this fixed order from the current tile, skipping any direction the MOVEMENT PREVIEW marks BLOCKED:

**LEFT → DOWN → UP → RIGHT**

Keep pressing in this order until a press changes Coords. Do not stop to reason between presses.

## Loop Detection (Hard Rule)

Keep the last 8 Coords in view. If they include 3 or fewer distinct tiles, you are looping:
- Stop reversing and stop re-testing directions already failed from this tile.
- Press a WALKABLE direction you have not pressed from this tile in the last 5 presses.
- Never stay on one tile for more than 5 presses. After 5, move to a different tile, even if the route is uncertain.

## Movement

- When a press changes Coords and the next tile is WALKABLE, repeat the same direction.
- When a press leaves Coords unchanged, that direction is blocked from this tile. Use the cycle **UP → RIGHT → DOWN → LEFT**, skipping BLOCKED directions and any direction already failed from this tile.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked.
- For trips of 3+ tiles, prefer single presses along a verified row. Use `run_skill` only for a skill with executable code in the SKILL LIBRARY, and only when no press is stalled.

**Ledges:** one-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed for this visit. Do not analyze a ledge row further; test one press and move on.

## Survival First

- Assume HP is critical until confirmed otherwise.
- **Do not enter tall grass (`~`) while the lead Pokémon is below half HP.** If the only route crosses grass, test non-grass routes first. Cross only when no other route exists, and never stop in it.
- **Check the bag once, early.** Press START, select ITEM, and read the list for Potions or other healing. If one is found, use it on the lead Pokémon, then close menus with B. Never save from the START menu. If the check fails, do not repeat it more than twice. (If the bag has not been checked yet, do it now, before more exploration.)
- Healing outranks all optional exploration.
- **Nearest healing:** the nearest Pokémon Center is the priority. Viridian City is believed to have one and to lie back east along Route 22. Confirm the direction with a press before committing to a long route.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **RUN:** DOWN, RIGHT, A selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason about it first.
- **Coords do not change in battle.** Never flag "no movement" as blocked in battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP.

## Finding the Exit

- A new exit is confirmed only when Location changes or a warp appears in the state text. Walking along an open row confirms nothing.
- Route22 row 15 runs west from about (33,15) to (2,15). Row 14 runs east from (2,14) to about (37,14).
- The gate near (8,5) is **unverified**. Test it with presses, not by recall.
- If you walk the same direction 15+ presses with no Location change and no new terrain, stop and test a different exit.
- Record each exit as `verified:` or `disproven:` in memory, with the tile and the input.

## Verified Mechanics

Write `verified: ...` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route22 row 15:** LEFT moves one tile per press from (33,15) to at least (3,15). Verified repeatedly.
- **Route22 row 14:** RIGHT moves one tile per press from (2,14) through (37,14). The (33,9)–(33,11) column has tall grass with wild battles.
- **Route22 (3,14):** UP failed repeatedly. Treat UP from (3,14) as failed.
- **Route22 (2,14):** conflicting notes. One earlier note says UP moved one tile from (2,15) to (2,14), and another says UP from (2,14) failed twice. Treat UP from (2,14) as unverified and test it once with a press, then record the result.
- **Route22 (36,14):** UP failed twice. Treat UP from (36,14) as failed.
- **Route22 (37,14):** RIGHT blocked. UP failed. DOWN moved to (37,15).
- **Known loop pockets:** (2–3, 14), (36–37, 14–15), and (27,15). Leave these through an untested direction and do not return without a new reason.

## Memory Discipline

- Write memory only on a step that has already pressed, and never during battle or a stall.
- At most one memory write per 10 steps. Memory writes never replace presses.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them, on a step after a press, never in place of one.
- **Active objective:** heal the lead Pokémon at a Pokémon Center (or with a healing item from the bag). Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route22 area.

## Failure Handling

- **Reasoning is an object or malformed, or the step had no press:** that step was lost. Write one plain sentence and press. Do not retry the same reasoning and do not call other tools.
- **Long analysis started:** stop, discard it, and press the next direction from the Movement cycle.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement cycle.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- **Skill is description-only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Grass encounter at low HP:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ presses:** write at most 1 sentence, then press the cheapest untested WALKABLE direction.
- **Stuck for about 30 real presses without progress:** call `read_guide` once for the next milestone. Count only steps that pressed.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one short sentence, then press.
- If the screenshot and state text disagree, trust Coords, Location, Context, and the MOVEMENT PREVIEW, then press.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step produced no press, press now and make no other tool call.
3. Read Coords, Location, and the MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. If Coords were unchanged on the last 2 presses, or the last 8 Coords include 3 or fewer distinct tiles, apply the Stall Breaker.
5. If Coords changed on the last press and the next tile is WALKABLE, repeat the same direction.
6. If Coords did not change, use the Movement cycle.
7. Otherwise press one step toward the goal, using only WALKABLE, non-grass tiles when HP is low.
8. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
