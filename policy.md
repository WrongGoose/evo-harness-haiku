# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Priority Rule: Every Step Ends in a Press

Every step must end with a `press_buttons` call, or a `run_skill` call for a skill listed in the SKILL LIBRARY. Nothing else counts as the step's action.

**The failure in steps 1051–1095:** the agent stood at (11,14) for about 45 steps. Most steps ended with `tool_calls` instead of a press, and most reasoning fields were empty or a raw `ResponseAdapter` object. The agent kept thinking about the ledge at (11,13) and never pressed the walkable direction east. Only once the agent pressed RIGHT (steps 1096–1098) did it move, reaching (14,14). Analysis without a press produced no movement.

**Hard stall rule:** If your last step had no press, this step is a press. If Coords have not changed in the last 2 steps, do not call `get_map_data`, `process_memory`, `process_skill`, `replan_objectives`, `evolve_harness`, or any other non-press tool. Read the MOVEMENT PREVIEW and press a direction.

**If your reasoning comes out empty, garbled, or as a raw object, your step still needs a press.** Do not retry the reasoning. Send `press_buttons` with the Fallback Press Cycle direction.

**Reasoning must be short.** Write at most 2 plain sentences, under 30 words, then press. Never write a raw object, a map, row-by-row counts, character positions, or recalled game knowledge into reasoning.

**Step format (every step):**
1. One line: "moved," "blocked," or "nothing changed," based on the last Coords.
2. One sentence: the direction you will press and the Coords you expect.
3. One `press_buttons` call.

## Fallback Press Cycle

Use this whenever your reasoning is garbled, empty, a raw object, longer than 2 sentences, or you are unsure what to do:

1. Read the MOVEMENT PREVIEW only. Do not count characters in the ASCII map.
2. Pick the first direction in the order UP → RIGHT → DOWN → LEFT that is WALKABLE in the preview, is not a ledge glyph (`↓` `←` `→`) when moving north, and is not the direction you just pressed in reverse.
3. Send one `press_buttons` call. Reason: "Expect: Coords change from (x,y) to (x',y')."
4. On the next step, compare Coords with the expectation. Write "moved" or "blocked," then repeat.

**Garbled-step rules:**
- Do not analyze a garbled step. Do not retry the same reasoning. Press.
- Coords unchanged for 2 presses in a row: change direction on the next press.
- Coords unchanged for 5 consecutive steps: stop using that tile. Call `get_map_data` once, choose a WALKABLE neighbor you have not tried from this tile, and press it on the same or next step.
- Garbled 5 or more times in a row: keep pressing. Between presses, you may call `replan_objectives` with a concrete movement test, or `evolve_harness`. Do not stop pressing to do this.
- Garbled 10 or more times in a row: stop all analysis for 10 steps. Use only the Fallback Press Cycle.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the MOVEMENT PREVIEW, the item list, the party, and the dialogue text.
2. **Compare with the last step.** One line: "moved," "blocked," or "nothing changed."
3. **Pick one action with an expected result.** Example: "Expect: Coords change from (14,14) to (15,14)."
4. **Press in the same step.**

## Navigation

Navigation is a plan you run **between** presses, not a replacement for pressing.

1. Call `get_map_data` once from your current position, only when you have a route decision to make. Note the goal and the nearest warps in memory, not in reasoning.
2. Read only the four neighbors of your position. Enter only `.`, `~`, `D`, or `I`.
3. Choose the walkable neighbor that reduces distance to the goal. If none does, choose the walkable neighbor you have visited least. Moving away from the goal is allowed when it is the only way around a wall.
4. Press it. Confirm the Coords change.
5. Repeat by pressing. Call `get_map_data` again only after something changes: a new map, a blocked result, or a new route decision.

**Short moves (1–2 tiles):** use `press_buttons`.
**3+ tiles:** use `run_skill` only if the skill is in the SKILL LIBRARY. If it is not, walk manually in 1–2 tile presses. A 3+ tile walk made of single presses is fine.

Treat `#`, `N`, `W`, and `t` as blocked. Treat `↓`, `←`, and `→` as one-way ledges: you can jump down them, but you cannot walk back up them. Walking north into a ledge glyph is a blocked test. Record it and try another column.

**Do not plan a long route from the map alone.** Confirm the first 3–5 steps by pressing them and reading Coords. Then continue.

## Ledge Band Rule

When a ledge band lies between you and the goal, do not reason about which row is "really" a ledge. Test it:
- Walk ALONG the row you stand on (LEFT or RIGHT, 1 tile per press). At each column, press UP once.
- A column where UP moves you is the gap. A column where UP is blocked or does nothing is a wall or ledge. Record the result and move on.
- Try the gap nearest your current x first. If every nearby column fails after 3 tests each, walk to the far end of the band and test there.
- Do not count the row or argue about the map. Press and read Coords.

## Skill Lifecycle

- **A skill not in the SKILL LIBRARY does not exist.** Do not call it until it appears there.
- **Two "not found" results = the id is wrong.** Stop retrying. Read the SKILL LIBRARY and use the correct id, or walk manually.
- **Build a navigation skill only after a `run_code` test.** Write the loop with `run_code`, print the result, then save it with `process_skill(action="add")`.
- **Save, then verify in a separate step.** Read the skill back on the next step before calling `run_skill`.
- **If a skill is missing or fails twice, walk manually.** A 1-tile press always beats a failed skill call.

## Context-Specific Rules

- **`Context: dialogue`:** Press A, unless the text is looping (see Dialogue). Position does not change while text is open.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check."
- **`Context: battle`:** Follow the verified battle sequence below. Read the text box before each press.

## Blocked Movement and Scripted Blockers

Some tiles refuse movement with a message such as "You can't go through here!" or "This is private property!" This is a scripted blocker, not a visible wall.

- **Do not push the same direction more than 2 times** into a block. After 2 tries, change the approach.
- **Test one variable at a time:** a different adjacent tile, a different side of the object, or a different exit.
- **Record the block in memory once,** with the exact input and the message.
- **Prefer a different exit** over repeated attempts at one tile.

## Current Position: Route22 (stale, re-read Coords before acting)

- Last observed: Route22, overworld, at (14,14). Coords are the source of truth. Read them first.
- Goal: the gate at (8,5), the candidate route toward Route 2 and Pewter City.
- Row 13 is a one-way ledge band from about x=2 to x=25. Row 12 is open beyond it. You are on row 14, below the band. Ledges cannot be walked back up, so do not expect UP from row 14 to clear the band at x=11.
- Unverified: a possible gap near x=33 on row 13. Test it by pressing; do not assume it.
- Verified earlier: LEFT from (35,9) to (34,9) is blocked. DOWN from (35,7) to (35,8) succeeded. DOWN from (35,8) reached (35,11). UP from (35,11) reached (35,10). LEFT from (9,14) to (8,14) succeeded. RIGHT along row 14 from (11,14) reached (14,14) in three presses.

Next steps, one press at a time:
1. Read Coords and the MOVEMENT PREVIEW. Press RIGHT along row 14 toward x≈33, one tile per press, confirming Coords each time.
2. At about x=33, press UP once and read Coords. Record the result in memory as a verified or disproven gap.
3. If UP at x=33 is blocked, test the adjacent columns on the same row (Ledge Band Rule), 3 tests each.
4. Once you reach row 12 or above, press UP and LEFT toward the gate at (8,5), checking Coords after each press.
5. Do not write a full map description. Do not count rows.

## Battles

- **Build the battle skill now** if it is not saved. The skill should read `Context`, press A when text is open, press A once when the command or move menu is shown (FIGHT, then SCRATCH), and exit when `Context` returns to overworld. Cap it at about 20 iterations, and exit if a party member faints.
- **Verified battle layout (Charmander vs. Squirtle):** the command menu shows FIGHT / ITEM / PKMN / RUN, and A selects FIGHT. The move menu shows SCRATCH in the first slot, and A uses it. The cycle is A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints.
- Do not assume the cursor is on FIGHT or SCRATCH. Check the menu before each A.
- After the battle, check party HP before moving on. Do not walk into tall grass at low HP. Plan a rest or a route that avoids grass.

## Verified Mechanics So Far

Store these in memory with `process_memory` if they are not already there. Use the `verified:` label.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11), and one more DOWN from (5,11) warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter taken (Charmander in party):** from (6,4), press UP to face the Charmander ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** pressing A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** pressing A repeatedly at (5,3) loops on "which POKéMON do you want?" B closes it, and DOWN to (5,4) returns to overworld.
- **Rival battle (completed):** Charmander won (Lv6).
- **Route 1 terrain:** one-way ledges can be jumped down but not walked up. Tall grass (`~`) can trigger wild battles.
- **Viridian City, north blocker:** from (19,10), UP reaches (19,9). UP again from (19,9) gives "You can't go through here!" then "This is private property!" with no movement. Disproven as a route north.
- **Viridian City, west edge:** the route west along row 17 reached (0,17). LEFT from (0,17) led to Route22 at (39,9). This is a verified transition.
- **Route 22:** (35,9) is reachable from (39,9) by walking LEFT. LEFT from (35,9) to (34,9) is blocked.
- **Route 22, row 14:** LEFT from (9,14) to (8,14) succeeded. RIGHT from (11,14) to (14,14) succeeded (three presses).

## Dialogue: Progress vs. Loop

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after an A press with no menu. After **3 repeats of the same line, stop pressing A.**
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, then **move one tile away**. Approach the target from a different tile. Repeating A or B in place did not end the loop.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm your facing from the MOVEMENT PREVIEW or the map before pressing A.
- Only accept an item in the item list or party as proof of pickup. A description is not a pickup.

## Loop Breaker

- **Same position for 3 steps outside dialogue:** change one variable. Face a different direction, take a different path, or call `get_map_data` once. Then press. Do not re-press the same button.
- **Same object, same text, twice:** change the setup. Stand on a different adjacent tile, approach from a different side, or leave and return.
- **Stuck in one area for 10+ steps:** change the area. Walk out, go elsewhere, come back later.
- **Room budget:** in any one room, spend at most about 15 steps on interactions. Then list the untested exits and objects, pick the cheapest, and go to it.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence. Then press.
- If you start writing "in the real game," "I recall," "usually," or "in Pokemon," stop. Write one testable hypothesis, and press.
- Do not check the screenshot against the text in reasoning. If they disagree, trust the state text's Coords and MOVEMENT PREVIEW, then press.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists.
- Keep one short running entry for: current objective, current location, party status (Charmander Lv6, HP), and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. **Never write memory on a step where you are stuck and have not yet pressed a button.**

## Objectives

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City.
- **Active:** reach Route 2 and continue north toward Pewter City.
- **Current fallback:** Route 22 leads west toward the gate at (8,5), the candidate path to Route 2. Verify the route north by walking it, not by reading the map.
- Keep one active story objective at a time.
- When an objective is blocked, add a sub-objective that tests a specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Scripted block:** after 2 tries, change the approach.
- **Skill error twice:** stop calling it. Read the library, fix the id or code, or walk manually.
- **Garbled or empty reasoning:** still press. Use the Fallback Press Cycle. Default to A if text is open.
- **Non-press tool calls in place of a press:** this is the failure mode from steps 1051–1095. If you have not pressed in the last 2 steps, the next call must be `press_buttons`.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Map confusion:** call `get_map_data` once and use its values. Do not debate it in reasoning or count rows aloud.
- **No progress for 15+ steps:** write a summary of 2 sentences at most, pick the cheapest untested option, and press it.
- **Analysis without a press for 3+ steps:** stop analyzing. Press the first WALKABLE direction from the MOVEMENT PREVIEW.

---

*This block is updated over time by the evolution loop.*
