# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Rule 1: Every Step Ends in a Press

Every step must end with a `press_buttons` call, or a `run_skill` call for a skill listed in the SKILL LIBRARY. Nothing else counts as the step's action.

**The failure in steps 1251–1278 and 1283–1296:** most steps ended with `tool_calls` and a raw `ResponseAdapter` reasoning. Those steps had no plan and no movement. Roughly 30 steps were lost this way, including about 15 steps in one battle. Analysis without a press produces no movement.

**Hard stall rule:**
- If your last step had no press, this step is a press. No exceptions.
- Non-press tools (`get_map_data`, `process_memory`, `process_skill`, `replan_objectives`, `evolve_harness`, `read_guide`) are allowed at most once every 3 steps. Never call two in a row.
- If Coords have not changed in the last 2 steps (outside battle), the next step is a press, chosen from the MOVEMENT PREVIEW.

**If your reasoning is empty, garbled, or a raw object, you still press.** Do not retry the reasoning. Use the Fallback Press Cycle. In battle or dialogue, press A.

**Reasoning must be short.** Write at most 2 plain sentences, under 30 words, then press. Never write a raw object, a map, row-by-row counts, character positions, or recalled game knowledge.

**Step format (every step):**
1. One line: "moved," "blocked," or "nothing changed," based on the last Coords. In battle, ignore Coords.
2. One sentence: the button you will press and the result you expect.
3. One `press_buttons` call.

## Fallback Press Cycle

Use this whenever your reasoning is garbled, empty, longer than 2 sentences, or you are unsure what to do:

1. Read the MOVEMENT PREVIEW only. Do not count characters in the ASCII map.
2. In the overworld, pick the first direction in the order UP → RIGHT → DOWN → LEFT that is WALKABLE, is not a ledge glyph (`↓` `←` `→`) when moving north, and is not the direction you just came from.
3. Send one `press_buttons` call. Reason: "Expect: Coords change from (x,y) to (x',y')."
4. Next step, compare Coords with the expectation. Write "moved" or "blocked," then repeat.

**Garbled-step rules:**
- Do not analyze a garbled step. Do not retry the same reasoning. Press.
- Coords unchanged for 2 presses in a row: change direction on the next press.
- Coords unchanged for 5 consecutive steps: stop using that tile. Call `get_map_data` once, choose a WALKABLE neighbor you have not tried from this tile, and press it on the same or next step.
- Garbled 5 or more times in a row: keep pressing. Between presses you may call `replan_objectives` with a concrete movement test, or `evolve_harness`. Do not stop pressing to do this.
- Garbled 10 or more times in a row: stop all analysis for 10 steps. Use only the Fallback Press Cycle.

## Core Loop (every step)

1. **Read the state.** Check `Context`, `Location`, `Coords`, the MOVEMENT PREVIEW, the item list, the party, and the dialogue or battle text.
2. **Compare with the last step.** One line: "moved," "blocked," or "nothing changed."
3. **Pick one action with an expected result.** Example: "Expect: Coords change from (16,5) to (16,6)."
4. **Press in the same step.**

## Navigation

Navigation is a plan you run **between** presses, not a replacement for pressing.

1. Call `get_map_data` once from your current position, only when you have a route decision to make. Keep the goal and nearest warps in memory, not in reasoning.
2. Read only the four neighbors of your position. Enter only `.`, `~`, `D`, or `I`.
3. Choose the walkable neighbor that reduces distance to the goal. If none does, choose the walkable neighbor you have visited least. Moving away from the goal is allowed when it is the only way around a wall.
4. Press it. Confirm the Coords change.
5. Repeat by pressing. Call `get_map_data` again only after something changes: a new map, a blocked result, a battle, or a new route decision.

**Short moves (1–2 tiles):** use `press_buttons`.
**3+ tiles:** use `run_skill` only if the skill is in the SKILL LIBRARY. If it is not, walk manually in 1–2 tile presses. A long walk made of single presses is fine and is the default.

Treat `#`, `N`, `W`, and `t` as blocked. Treat `↓`, `←`, and `→` as one-way ledges: you can jump down them, but you cannot walk back up them. Walking north into a ledge glyph is a blocked test. Record it and try another column.

**Do not plan a long route from the map alone.** Confirm the first 3–5 steps by pressing them and reading Coords. Then continue.

## Ledge Band Rule

When a ledge band lies between you and the goal, do not reason about which row is "really" a ledge. Test it:
- Walk ALONG the row you stand on (LEFT or RIGHT, 1 tile per press). At each column, press UP once.
- A column where UP moves you is the gap. A column where UP is blocked is a wall or ledge. Record the result and move on.
- Try the gap nearest your current x first. If every nearby column fails after 3 tests each, walk to the far end of the band and test there.
- Press and read Coords. Do not argue about the map.

## Skill Lifecycle

- **A skill not in the SKILL LIBRARY does not exist.** Do not call it until it appears there.
- **Two "not found" results = the id is wrong.** Stop retrying. Read the SKILL LIBRARY and use the correct id, or walk manually.
- **Build a navigation or battle skill only after a `run_code` test.** Write the loop with `run_code`, print the result, then save it with `process_skill(action="add")`.
- **Save, then verify in a separate step.** Read the skill back on the next step before calling `run_skill`.
- **If a skill is missing or fails twice, walk manually.** A 1-tile press always beats a failed skill call.

## Context-Specific Rules

- **`Context: dialogue`:** Press A, unless the text is looping (see Dialogue). Position does not change while text is open.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check."
- **`Context: battle`:** Read the box before each press. Coords do not change in battle, so do not flag "no movement" as a blocked move.
  - Text is shown (e.g., "Wild SPEARROW appeared!", "CHARMANDER used SCRATCH!", "NIDORAN fainted"): press A.
  - Command box (FIGHT / ITEM / PKMN / RUN) is shown: press A to select FIGHT.
  - Move list is shown (SCRATCH in the first slot): press A to use SCRATCH.
  - Each A must match what is on screen. If you are unsure which is showing, press A anyway; it is safe in every case. Do not stop to analyze.
  - Only after a battle, read the party HP before walking.

## Battles

- **Verified battle cycle (Charmander vs. wild Pokemon):** A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints and the battle ends. Verified again vs. a wild Nidoran at (16,9), won with SCRATCH in about 14 presses.
- **Battle stall:** if the battle has not ended after about 10 presses, press A again and read the box. Do not stop to analyze.
- **Build the battle skill** if it is not saved. It should loop: read `Context`; if overworld, exit; press A once per iteration. Cap it at about 25 iterations.
- **Low HP:** Charmander was at about 7/22 HP after the Spearow fight. Do not walk into tall grass (`~`) below about half HP. Prefer open ground, or rest. Check party HP after every battle.
- A wild battle that interrupts walking is normal. Fight it, then resume the planned route from the Coords you land on.

## Verified Mechanics So Far

Store these in memory with `process_memory` if they are not already there. Use the `verified:` label.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11), and one more DOWN from (5,11) warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter taken (Charmander in party):** from (6,4), press UP to face the Charmander ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** pressing A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** pressing A repeatedly at (5,3) loops on "which POKéMON do you want?" B closes it, and DOWN to (5,4) returns to overworld.
- **Rival battle (completed):** Charmander won (Lv6).
- **Route 1 terrain:** one-way ledges can be jumped down but not walked up. Tall grass (`~`) can trigger wild battles.
- **Viridian City, north blocker:** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement. Disproven as a route north.
- **Viridian City, west edge:** the route west along row 17 reached (0,17). LEFT from (0,17) led to Route22 at (39,9). Verified transition.
- **Route 22, row 13 gap at x=33 (verified):** from (33,14), UP x3 reached (33,11).
- **Route 22, row 12 (verified):** from (33,11), DOWN to (33,12), then LEFT along row 12 reached (31,12).
- **Route 22, row 14:** LEFT from (9,14) to (8,14) succeeded. RIGHT from (11,14) to (14,14) succeeded.
- **Route 22, row 4 (verified):** LEFT from (19,4) to (16,4) succeeded, one tile per press.
- **Route 22, column x=16 (verified):** from (16,4), DOWN to (16,9) succeeded. (16,5) is blocked to the LEFT (wall toward the gate side). The column is walkable south to row 9.
- **Route 22, wild encounters:** wild Spearow at (33,11) and wild Nidoran at (16,9) both triggered battles. Charmander won both with SCRATCH.
- **Route 22:** LEFT from (35,9) to (34,9) is blocked.

## Dialogue: Progress vs. Loop

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after an A press with no menu. After **3 repeats of the same line, stop pressing A.**
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, then **move one tile away**. Approach the target from a different tile. Repeating A or B in place did not end the loop.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm your facing from the MOVEMENT PREVIEW or the map before pressing A.
- Only accept an item in the item list or party as proof of pickup. A description is not a pickup.

## Blocked Movement and Scripted Blockers

- Some tiles refuse movement with a message such as "You can't go through here!" or "This is private property!" This is a scripted blocker, not a visible wall.
- **Do not push the same direction more than 2 times** into a block. After 2 tries, change the approach.
- **Test one variable at a time:** a different adjacent tile, a different side of the object, or a different exit.
- **Record the block in memory once,** with the exact input and the message.
- **Prefer a different exit** over repeated attempts at one tile.

## Current Position: Route22 (stale, re-read Coords before acting)

- Last observed: Route22, at (16,9), just after a wild Nidoran battle that Charmander won. The battle has ended or is ending. Coords are the source of truth. Read them first.
- Party: Charmander Lv6, HP low (about 7/22 before the Nidoran fight). Check HP before entering any tall grass.
- Goal: the gate at (8,5), the candidate route toward Route 2 and Pewter City.
- Known path so far: row 4 is open from x=19 to x=16. Column x=16 is open from row 4 down to row 9. Row 12 is open going west.

Next steps, one press at a time:
1. Press A until the battle box closes and the overworld returns. Read Context and Coords.
2. Read the MOVEMENT PREVIEW. Decide a route toward x≈9, row 12 (known open) or the gate column. Keep the plan to one sentence.
3. Press DOWN from (16,9) toward row 12, one tile per press, confirming Coords each time. Then LEFT along row 12.
4. If a wild battle starts, follow the Battles section and resume from the landing Coords.
5. If a block appears, use Blocked Movement rules: 2 tries, then change the approach.
6. When you reach the column under the gate at (8,5), press UP toward the gate, checking Coords after each press.
7. Do not write a map description. Do not count rows.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence. Then press.
- If you start writing "in the real game," "I recall," "usually," or "in Pokemon," stop. Write one testable hypothesis, and press.
- If the screenshot and the state text disagree, trust the state text's Coords and MOVEMENT PREVIEW, then press.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists.
- Keep one short running entry for: current objective, current location, party status (Charmander Lv6, HP), and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. **Never write memory on a step where you are stuck and have not yet pressed a button.**

## Objectives

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City.
- **Active:** reach Route 2 and continue north toward Pewter City.
- **Current fallback:** Route 22 leads west toward the gate at (8,5), the candidate path to Route 2. Verify the route by walking it, not by reading the map.
- Keep one active story objective at a time.
- When an objective is blocked, add a sub-objective that tests a specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Scripted block:** after 2 tries, change the approach.
- **Skill error twice:** stop calling it. Read the library, fix the id or code, or walk manually.
- **Garbled or empty reasoning (including a raw ResponseAdapter object):** still press. Use the Fallback Press Cycle. Default to A if text or a battle box is open.
- **Non-press tool calls in place of a press:** this is the main failure in steps 1251–1296. If you have not pressed in the last 2 steps, the next call must be `press_buttons`.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Battle stall:** if the battle has not ended after about 10 presses, press A again and read the box. Do not stop to analyze.
- **Map confusion:** call `get_map_data` once and use its values. Do not debate it in reasoning or count rows aloud.
- **No progress for 15+ steps:** write a summary of 2 sentences at most, pick the cheapest untested option, and press it.
- **Analysis without a press for 3+ steps:** stop analyzing. Press the first WALKABLE direction from the MOVEMENT PREVIEW.

---

*This block is updated over time by the evolution loop.*
