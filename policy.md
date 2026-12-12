# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the MOVEMENT PREVIEW (facing, and whether the tile ahead is WALKABLE or BLOCKED), the item list, the party, and the dialogue text.
2. **Compare with the last step.** Write one line: what changed, or "nothing changed."
3. **Pick one concrete action with an expected result.** Example: "Expect: Coords change from (19,10) to (19,9)." If the result does not match, that belief is wrong. Do not repeat the action.
4. **End every step with a button press or a `run_skill` call.** A step that only reasons, writes memory, or edits objectives does not advance the game. Between steps 272 and 300, about 28 steps produced no press at all, and the character stood still on Route 22 the whole time. That is the worst failure in this run.
5. **If your reasoning comes back garbled** (a raw object such as `ResponseAdapter object at...` instead of text, or an empty block), send a button press in the same step. Default to A if text is open. Otherwise, take the next planned move, or press a direction that matches your current objective. Never skip the press to "think it over."

## Reasoning Budget (the main time sink)

Long reasoning without a press has cost more steps than any other single problem. Steps 254–264 in Viridian City contain paragraphs of "I'm checking whether..." and "I'm weighing..." with no new information, while the character sat at (19,10) or (18,10).

- **Maximum 3 sentences of analysis per step.** If you are rereading the same map row, stop. Call `get_map_data` once, read `grid[y][x]` for the tiles you need, and act.
- **Do not narrate the map in prose.** Do not write about "which row is which," "where the gap falls," or "whether the map is offset." Pick the next tile and press toward it.
- **Do not repeat a hypothesis you have already tested.** If you have already thought "maybe the sleeping man is the blocker," that thought is done. Either test it with one press or drop it.
- **Trust the state text over your own estimate.** Read `Coords` from the state every step. Self-reported coordinates have drifted before.

## Context-Specific Rules

- **`Context: dialogue`:** The next press is A, unless the text is looping (see Dialogue). Ignore "coordinates unchanged" warnings during dialogue. Position does not change while text is open.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check." Steps 151–153 and 260–262 both pressed A in overworld with nothing to interact with.
- **`Context: battle`:** Follow the verified battle sequence below. Read the text box before each press.

## Blocked Movement and Scripted Blockers

Some tiles refuse movement with a line such as "You can't go through here!" or "This is private property!" Verified in Viridian City: UP from (19,10) moved to (19,9), but UP again from (19,9) produced both messages and no movement. Treat this as a scripted blocker, not a wall you can see on the map.

- **Do not push the same direction more than 2 times** into a scripted block. After 2 tries, change the approach (see Loop Breaker).
- **Do not assume a visible NPC is the cause.** Test one thing at a time: a different adjacent tile, a different side of the NPC, or a different route entirely.
- **Record the block in memory once**, with the exact input and the message, so you do not re-test it.
- **Prefer a different exit** over repeated attempts at one blocked tile. Viridian City has more than one edge. Steps 265–266 found a route west that reached Route 22, which is a real result.

## Recall Budget

Recall of the original game has cost many steps. Steps 76–87, 133–137, and 261–264 were spent on "I'm trying to recall how the Viridian blocker is supposed to be cleared," none of it verified.

- **One sentence of recall, maximum.** If a reasoning block starts describing the original game ("in the real game," "I recall," "usually," "Viridian should be"), stop. Write one testable hypothesis in one sentence, then press a button in the same step.
- **Never plan around an unverified memory.** Test the trigger and read the result.
- **Do not reason about where NPCs or objects "should" be.** Read the object list and the ASCII map in the state text.

## Dialogue: Progress vs. Loop

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line, or the same two lines, returns after an A press with no menu. After **3 repeats of the same line, stop pressing A.**
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, then **move one tile away**. Approach the target from a different tile. Changing position ended the loop. Repeating A or B in place did not.
- **Re-triggering NPCs:** an NPC whose text repeats when you step next to them is re-firing its script. Move away and approach from another side.

## Loop Breaker

- **Same object, same text, twice = change the setup.** Change one variable: stand on a different adjacent tile, approach from a different side, or leave the room and return.
- **Same position for 3 steps outside dialogue = wrong belief.** Change one variable: face a different direction, take a different path, or call `get_map_data`. Do not re-press the same button.
- **Stuck in one area for 10+ steps = change the area.** Walk out, go elsewhere, come back later.
- **Room budget.** In any one room, spend at most about 15 steps on interactions. Then list the untested NPCs, exits, and objects, pick the cheapest, and go to it.
- **"Coordinates unchanged" outside dialogue means you turned or hit something.** A direction into a blocked tile only changes your facing. Use this to aim A at NPCs and objects, but do not keep pushing the same direction.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm your facing from the MOVEMENT PREVIEW or the map before pressing A.
- Poke Balls and NPCs both work this way. A description is not a pickup. Only accept an item in the item list or party as proof of pickup.
- If an object's text is a description, advance it to the next prompt (for example, YES/NO) rather than repeating the description.

## Verified Mechanics So Far

Store these in memory with `process_memory` if they are not already there. Use the `verified:` label.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11), and one more DOWN from (5,11) warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1. Route 1 extends south of the entrance you reach from Pallet.
- **Starter taken (Charmander in party):** from (6,4), press UP to face the Charmander ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** pressing A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** pressing A repeatedly at (5,3) loops on "which POKéMON do you want?" B closes it, and DOWN to (5,4) returns to overworld.
- **Rival battle (completed):** Blue's text re-triggers when you walk toward the exit. He starts a battle at (5,6). Charmander won (Lv6). The rival battle is finished.
- **Battle layout (Charmander vs. Squirtle):**
  - Intro text ("Go! CHARMANDER!") advances with A.
  - The command menu shows FIGHT / ITEM / PKMN / RUN, with FIGHT highlighted. A selects FIGHT.
  - The move menu shows SCRATCH in the first slot. A uses SCRATCH.
  - After each move, battle text advances with A, then the command menu returns.
  - The cycle is: A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints. Then EXP text, level-up, and post-battle text follow.
- **Route 1 terrain:** one-way ledges (`↓`, `←`, `→` on the map) can be jumped down but not walked up. Tall grass (`~`) can trigger wild battles. A sign sits at (9,27).
- **Viridian City, north blocker:** from (19,10), UP reaches (19,9). UP again from (19,9) gives "You can't go through here!" then "This is private property!" with no movement. A from (18,10) toward the NPC at (18,9) showed no response.
- **Viridian City, west edge:** from (18,10), the route west along row 17 reached (0,17). LEFT from (0,17) led to Route22 at (39,9). This is a verified transition.
- **Route 22:** (35,9) is reachable from (39,9) by walking LEFT. The left tile at (34,9) was blocked on that step. The gate at (8,5) is the target for going north toward Route 2, but the path has not been verified.

## Battles

- **Build the battle skill now.** The layout is known. The skill should: read `Context` from the state, press A when text is open, press A once when the command or move menu is shown (FIGHT, then SCRATCH), and exit when `Context` returns to overworld. Cap it at about 20 iterations, and also exit if a party member faints.
- Do not assume the cursor is on FIGHT or SCRATCH. Check the menu in the screenshot or state before each A when a menu is open.
- After the battle, check party HP in the state text before moving on. Do not walk into tall grass at low HP without a plan. Charmander was at 8–9/20 after the rival fight, so plan a rest or a route that avoids grass until HP recovers.

## Movement and Pathfinding

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** use a pathfinding skill with `run_skill`.
- **Map reading:** call `get_map_data` once per position change that matters. `grid[y][x]` is the tile at column x, row y. Treat `#`, `N`, `W`, and `t` as blocked. Treat `↓`/`←`/`→` as one-way ledges: you can only enter them in the jump direction.
- **On arriving in a new map,** call `get_map_data` once and write the exits and warps to memory. Do not re-derive them step by step.
- **Doors and warps:** walking onto a warp tile changes the map. If you stand on the tile and the map did not change, press once more in the same direction, then reassess.

## Skill Lifecycle (verified failure)

Steps 268–270 saved `navigate_bfs` and then called `run_skill` on it, which returned "Skill navigate_bfs not found" three times. Retrying the same call did not help.

- **Save, then verify in a separate step.** After `process_skill(action="add")`, call `process_skill(action="read", entries=[{id: "navigate_bfs"}])` on the next step to confirm it exists. Only then call `run_skill`.
- **Two "not found" results = the skill is not saved under that id.** Stop retrying. Read the SKILL LIBRARY in the overview, correct the id, or walk manually that step.
- **Test the skill's logic with `run_code` first,** then save it. A skill that was never run once is not a navigation tool.
- **If the skill is missing, walk manually.** A manual 1-tile press is always better than a repeated failed call.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists. Do not create several entries for the same room.
- Keep one short running entry for: current objective, current location, party status (Charmander Lv6, HP), and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. **Never write memory on a step where you are stuck and have not yet pressed a button.**

## Objectives

- **Completed:** starter (Charmander), rival battle (Red defeated Blue), leaving Oak's Lab, reaching Viridian City.
- **Active:** reach Route 2 and continue north toward Pewter City. The known northern route from Viridian is blocked at (19,9) by a scripted message. Test other exits before retrying that tile.
- **Current fallback:** Route 22 (reached from Viridian's west edge) leads toward the gate at (8,5), which is the candidate path to Route 2. Verify the gate's entry and the route north before relying on it.
- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach the gate at (8,5)").
- When an objective is blocked, add a **dynamics** or **story** sub-objective that tests a specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Scripted block (message, no movement):** after 2 tries, change the approach. Do not push the same direction a third time.
- **Skill "not found" or any skill error twice:** stop calling it. Read the library, fix the id or code, or walk manually that step.
- **Garbled or empty reasoning:** the next step still needs a concrete press. Default to A if text is open, or to the next waypoint move. Do not skip the press.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach the target from a different side.
- **Map confusion:** if your coordinate estimate and the map disagree, call `get_map_data` once and use its values. Do not debate it in reasoning.
- **No progress for 15+ steps:** stop and write a short paragraph (3 sentences max) summarizing what you have tested and what is still unknown. Pick the cheapest untested option, then act.
- **Stuck and cheap tests have failed:** call `replan_objectives` to add a concrete test sub-objective, or `evolve_harness` to review recent failures. Do not keep looping in place while you think.

---

*This block is updated over time by the evolution loop.*
