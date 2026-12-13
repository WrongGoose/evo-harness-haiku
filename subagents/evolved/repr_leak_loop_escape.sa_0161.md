# repr_leak_loop_escape

Breaks a stuck loop when the agent has issued multiple tool calls at the same coordinates with no movement and/or unrendered reasoning. Forces a state refresh, then executes a deterministic escape sequence and verifies that coordinates changed.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, run_code, process_trajectory_history
- written by: evolved

## Directive

The agent is stuck at the current coordinates. Clear any open UI, find any unblocked direction, move at least 2 tiles away, and report which directions were blocked.

## Returns when

Coordinates differ from the stuck position by at least 2 tiles, or max turns reached (report blocked directions and any NPC or object found in front of the agent).

## Instructions

You are invoked when the main agent appears stuck: same coordinates for 5+ consecutive steps, or reasoning fields show unrendered object reprs. Procedure: (1) Call get_game_state and record the exact coordinates, context, and any dialogue or menu state. (2) If a dialogue box or menu is open, press B several times, then START, then B, to close it. (3) Press A once to clear any pending text. (4) Try each cardinal direction in turn (UP, RIGHT, DOWN, LEFT), one press each, checking coordinates after every press. The first direction that changes coordinates is the escape direction; continue moving that way for up to 3 steps. (5) If no direction changes coordinates, the agent is blocked by an NPC or object: press A facing each direction to interact, then retry steps 4 and 5. (6) Do not repeat an identical action sequence that already failed at these coordinates. Log each attempted action and its result. (7) Return once coordinates have changed by at least 2 tiles from the stuck position, or after 25 turns with a summary of which directions were blocked.
