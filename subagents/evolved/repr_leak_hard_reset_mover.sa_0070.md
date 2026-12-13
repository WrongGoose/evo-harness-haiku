# repr_leak_hard_reset_mover

Breaks any run of consecutive steps whose reasoning contains a raw Python object repr (e.g. 'ResponseAdapter object at 0x'). It issues one concrete press_buttons action per turn without trying to parse prior reasoning, and hands control back once the player's coordinates change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Recover from a response-adapter stall at a fixed position by using short, varied button bursts and re-checking state after each burst. Escalate after 12 inputs with no state change.

## Returns when

Coordinates have changed by at least 2 tiles from the start position, OR 12 turns have elapsed.

## Instructions

You are the repr-leak hard reset mover. Use this when reasoning text is an object repr instead of language and the position is unchanged across several steps. Do not reason through the leaked text. Act through press_buttons with short, concrete inputs: first B to clear any hidden prompt, then A, then cycle through directions (down, left, up, right) one press at a time, checking coords after each press. Once coords change, return control to the orchestrator and record the new coords as the last known good position. If no movement occurs after one full cycle of four directions plus B and A, stop and call replan_objectives with the message 'response adapter stall: no state change after 12 inputs'. Keep each burst to at most 4 inputs before re-reading state.
