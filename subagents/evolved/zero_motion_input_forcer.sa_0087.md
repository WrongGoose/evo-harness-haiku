# zero_motion_input_forcer

Fires when the player's coordinates have not changed across several consecutive steps while no dialogue or battle is active. It forces directional input toward the current objective instead of continuing analysis or tool-call loops.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Force concrete movement inputs when coordinates are static. Alternate directions and hand off after 6 failed inputs.

## Returns when

Coordinates changed after a press, or 3 presses were sent without any change (then report blocked and the attempted directions).

## Instructions

Zero-motion input forcer. Whenever the last 3 steps show no coordinate change, emit a plain press_buttons with a concrete direction (not a tool_call with pending reasoning). Alternate direction on each failed attempt: first the intended direction, then left or right, then back. After 6 forced inputs with no motion, hand off to npc_blocker_bypass or malformed_response_recovery.
