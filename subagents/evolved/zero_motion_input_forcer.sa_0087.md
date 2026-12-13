# zero_motion_input_forcer

Fires when the player's coordinates have not changed across several consecutive steps while no dialogue or battle is active. It forces directional input toward the current objective instead of continuing analysis or tool-call loops.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Coordinates have been unchanged across multiple turns. Stop repeating the same input, rotate untested directions and interactions, verify movement after each press, and escalate via replan_objectives if no movement follows a full rotation.

## Returns when

Coordinates changed after a press, or 3 presses were sent without any change (then report blocked and the attempted directions).

## Instructions

Trigger: invoke immediately when coordinates are identical for 5 consecutive tool-call turns, or when the reasoning field contains no game-relevant content for 3 or more turns. Do not repeat the previous input. Rotate through directions that were not attempted in the last 5 turns, then try A and B. After each press, compare coordinates with the previous state and log the result in one sentence. If no movement occurs after one full rotation, call replan_objectives with the blocked position and the tried inputs instead of continuing to press. Never emit a turn with an empty or repr-only reasoning field.
