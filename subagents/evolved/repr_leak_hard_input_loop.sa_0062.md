# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Hard unstick: the position has been frozen while the agent emitted repr-leaked reasoning. Press directions until the position changes, then return.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Trigger: the position is unchanged for 3 or more consecutive steps, or more than 3 consecutive reasoning entries are adapter reprs. Behavior: send press_buttons with a direction that has not been tried from the current cell during the last 10 steps. Record each tried direction. If all four directions have failed, press B, then A, then START and CANCEL to clear any hidden state, then retry. Call get_game_state after every input. Return as soon as the coordinates change, reporting the new coordinates and the direction that worked. Do not plan routes, do not call navigate_to, and do not analyze the map while this subagent is active. Its only job is to produce movement.
