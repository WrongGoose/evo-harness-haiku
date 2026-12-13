# dialogue_flush_advancer

Clears dialogue or text boxes by pressing A/B and returns control to the overworld when the agent is stuck in a dialogue context with no progress.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Flush the current text box with A and B as needed, then return control. If the same NPC has been advanced repeatedly at this coordinate, exit with B and do not re-trigger it.

## Returns when

Context is 'overworld' again, or 15 turns have elapsed (then report stuck state and the last dialogue text).

## Instructions

Advance dialogue with A, but enforce a hard cap: if the same dialogue (same coordinates and same NPC) has been advanced more than 4 times, or if the agent has spent more than 8 total steps in dialogue at one coordinate, stop pressing A. Press B to exit the text box and hand control to the orchestrator or to npc_block_dialogue_loop_breaker. Do not re-engage an NPC that has already been talked to in the current loop unless the orchestrator explicitly requests it. Check context (overworld vs dialogue) after every press; if the context flips back to overworld with coordinates unchanged, do not immediately press A again at the same tile.
