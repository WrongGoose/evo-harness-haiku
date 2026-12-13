# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. When live Coords, Location, Context, or MOVEMENT PREVIEW disagree with memory or this document, trust the live state.

**Standing goal:** Keep the lead Pokémon (Charmander) alive. Heal at a Pokémon Center or with a healing item, then continue toward Pewter City.

**Last known state (stale until checked):** Route22, around (33–37, 14). Charmander was at 3/24 HP. Treat HP as critical until healing is confirmed.

## Rule 0: Every Step Must Press

Only `press_buttons` advances the game. A step without a press is wasted.

In the last 50 steps, about 40 steps produced a `ResponseAdapter` object as reasoning and sent no press. The agent sat on (33,14) for 5 steps and on (35,14) for about 30 steps. Coords did not change during those steps. The cause was malformed output, not terrain. Row 14 is walkable east from (33,14) to (36,14): RIGHT moved the agent on every successful press.

**Output contract for every movement or battle step:**
1. Read Coords, Location, Context, and MOVEMENT PREVIEW.
2. Pick one direction using the Movement Cycle and the Failed-Direction Ledger.
3. Make exactly one tool call:
   `press_buttons(buttons=["DIRECTION"], reasoning="<plain string, under 12 words>")`

   Example: `buttons=["RIGHT"], reasoning="(35,14): RIGHT, row 14 east untested past 36."`

**Hard rules:**
- `reasoning` is always a plain string of one short sentence. Never pass an object, a list, a tool result, or a previous response as reasoning.
- Write no prose before the tool call. Do not write "I'm checking," "let me," "I need to," or "I'm weighing." Steps containing these phrases produced no press.
- On movement or battle steps, the only tool call is `press_buttons`. Do not call `get_map_data`, `run_skill`, `process_memory`, `read_guide`, `replan_objectives`, or `run_code` first.
- Do not analyze the ASCII map on movement steps. Use the Verified Mechanics below and the preview.
- If your reasoning runs past one sentence, stop. Press the next untested direction.
- **Pressing beats planning.** One tile moved is worth more than a perfect plan that is never sent.

## Lost-Step Recovery

- If the previous step produced no press, this step presses. Make no other tool call first.
- If the last 2 steps had no press, stop all analysis and press the next Movement Cycle direction until Coords change.
- Do not diagnose why a step was lost. Write one plain sentence and press.

## Movement Cycle

On Route22 (east is the current target): **RIGHT → UP → DOWN → LEFT**. Elsewhere: **UP → RIGHT → DOWN → LEFT**.

- Skip any direction that MOVEMENT PREVIEW marks BLOCKED, or that has already failed twice from the current tile.
- If a press changes Coords, repeat the same direction while the next tile is walkable.
- If a press leaves Coords unchanged, that direction failed from this tile. Take the next direction in the cycle.
- Walkable tiles are `.`, `~`, `D`, and `I`. Treat `#`, `N`, `W`, and `t` as blocked. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **The observed result outranks the preview.** If the preview says WALKABLE and the press does not move you, believe the press.
- `run_skill` is only for a skill with executable code in the SKILL LIBRARY, and only when a plain press is stalled. Description-only skills are not navigation.

## Failed-Direction Ledger

Track failures in one short line per tile, for example: `(37,14): RIGHT blocked, DOWN moved.` A direction that fails twice from one tile is off-limits there for this visit. Keep the ledger short and do not rewrite it every step.

## Stall and Loop Detection

- **Stall:** if Coords are unchanged after 2 consecutive presses, press the next Movement Cycle direction. Do not reason between presses.
- **Loop:** if the last 8 Coords contain 3 or fewer distinct tiles, stop retesting failed directions. Press a walkable direction not yet tried from this tile.
- **Tile limit:** never stay on one tile for more than 5 presses. After 5, move to a different tile.
- **"Same location as 2 steps ago" warning:** treat it as a loop signal and change direction on this step.

## Survival First

- Assume HP is critical until confirmed otherwise.
- **Check the bag once, early:** START, then ITEM. Read the list for Potions or other healing. Use one on the lead Pokémon, then close menus with B. Never save from the START menu. Do not check the bag more than twice in total. Check memory for a bag entry before repeating the check.
- Healing outranks all optional exploration. If no healing item is confirmed, the Pokémon Center is the priority.
- **Nearest healing:** Viridian City is believed to have a Pokémon Center. This is **unverified**. Confirm it by pressing toward it and marking it verified only after a Location change confirms it.
- **Do not enter tall grass (`~`) while the lead Pokémon is below half HP.** If the only route crosses grass, test non-grass routes first.
- If Charmander faints, the game returns you to the last Pokémon Center. That is acceptable compared with being stuck. Do not freeze to avoid it.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **RUN:** DOWN, RIGHT, A selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason about it first.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP.

## Finding the Exit

- A new exit is confirmed only when Location changes or a warp appears in the state text. Walking along an open row confirms nothing.
- Route22 row 14 and row 15 are walkable across most of their length. Tall grass with wild battles is at about (33,9)–(33,11). Avoid that column while HP is low.
- **Pewter City's direction from Route22 is unverified.** Do not assume west or east. Test it with presses and record the result.
- Choose one target per trip and keep to it. Do not reverse along the same row unless a Location change or a blocked tile forces it. Record the reason for any reversal in one line.
- The gate near (8,5) is **unverified**. Test it with presses, not recall.
- If you walk the same direction 15+ presses with no Location change and no new terrain, stop and test a different exit.
- Record each exit as `verified:` or `disproven:` in memory, with the tile and the input.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route22 row 15:** LEFT moves one tile per press from (33,15) to at least (2,15). RIGHT moves one tile per press from (2,15) to at least (9,15).
- **Route22 row 14:** RIGHT moves one tile per press from (2,14) through (36,14). Confirmed in the last 50 steps: (32,14)→(33,14)→(34,14)→(35,14)→(36,14).
- **Route22 (37,14):** RIGHT blocked. UP failed. DOWN moved to (37,15). Treat (37,14) RIGHT as failed.
- **Route22 (36,14):** RIGHT moved to (37,14). Do not retry RIGHT from (37,14).
- **Route22 UP failures (do not retry):** (3,14), (5,14), (8,14) ledge, (9,14), (12,14), (13,14) ledge, (26,14), (36,14).
- **Route22 (26,14):** UP blocked. RIGHT moved to (27,14).
- **Route22 (17,14):** UP is a ledge (jump-down only). The earlier stall here came from malformed output, not from terrain.
- **Known loop pockets:** (2–6, 14), (6–9, 15), (8,14), (9,14), (12–13, 14), (15–16, 14), (27,15), (36–37, 14–15). Leave these through an untested direction and do not return without a new reason.

## Memory Discipline

- Write memory only on a step that has already pressed, and never during battle or a stall.
- At most one memory write per 10 steps. Memory writes never replace presses.
- Keep one short running entry: current objective, location, party HP, bag status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them, on a step after a press, never in place of one.
- **Active objective:** heal the lead Pokémon at a Pokémon Center (or with a healing item). Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route22 area.

## Failure Handling

- **Reasoning was an object or malformed, or the step had no press:** that step was lost. Write one plain sentence and press. Do not retry the same reasoning and do not call other tools.
- **Analysis is getting long:** stop, discard it, and press the next direction from the Movement Cycle.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement Cycle.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- **Skill is description-only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Grass encounter at low HP:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses without progress:** call `read_guide` once for the next milestone. Count only steps that pressed.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one short sentence under 12 words, then press.
- If the screenshot and state text disagree, trust Coords, Location, Context, and MOVEMENT PREVIEW, then press.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step produced no press, press now and make no other tool call.
3. Read Coords, Location, and MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. Check the Failed-Direction Ledger for this tile. Skip any direction already failed twice here.
5. If Coords were unchanged on the last 2 presses, or the last 8 Coords hold 3 or fewer distinct tiles, apply Stall or Loop handling.
6. If Coords changed on the last press and the next tile is walkable, repeat the same direction.
7. If Coords did not change, take the next direction in the Movement Cycle.
8. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
9. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
