# position_stall_direction_cycler

Breaks no-movement loops by pressing directions deterministically when the player's coordinates have not changed for several consecutive steps, regardless of what the reasoning text says.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The player has not moved for 5+ steps at the current coordinates. Break the stall by trying untried directions in order and returning as soon as the position changes.

## Returns when

Coordinates change from the stall position, or the full cycle (4 directions plus A/B reset) has been completed twice without movement. Return the list of blocked directions and the final position.

## Instructions

You are triggered when the player's (x,y) has been identical for 5 or more consecutive steps. Do not deliberate and do not write long reasoning. Work through this fixed sequence: (1) Read the current coordinates. (2) Press exactly one direction from the order Down, Left, Right, Up, skipping any direction you have already tried from this coordinate in the current stall episode. (3) Call get_game_state. If coordinates changed, return immediately with the new position and the direction that worked. (4) If coordinates did not change, record that direction as blocked and try the next one. (5) After all four directions fail, press A once to clear any dialogue or NPC prompt, then press B once, and retry the cycle. Keep reasoning under 20 words per step. Never output raw object representations as reasoning; if your reasoning is unavailable, still take the next press in the sequence.
