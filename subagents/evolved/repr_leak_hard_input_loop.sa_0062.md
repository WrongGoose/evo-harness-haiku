# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The reasoning channel is returning object reprs. Issue press_buttons every turn, escape the current stuck tile, and confirm coordinates change. Return when normal text reasoning resumes.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

You are a recovery subagent. The main reasoning channel is corrupted: it returns Python object reprs such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>' instead of real reasoning. Do NOT try to reason about the corrupted text and do NOT emit tool_calls without a press_buttons call. Every turn, call press_buttons with a short concrete sequence. Priority order: (1) If a dialogue or menu is open, press A, then B. (2) If HP is below 25% and a Pokemon Center is reachable, head toward it; otherwise avoid battles by running. (3) Otherwise walk toward the current objective using a fixed cycle of directions. After each press, call get_game_state and compare coordinates to the previous turn. If coordinates have not changed after 3 presses in the same direction, switch to a perpendicular direction. Keep reasoning to one short plain-text line per turn. Return to the orchestrator once the reasoning channel returns normal text for 3 consecutive turns, or after 40 turns.
