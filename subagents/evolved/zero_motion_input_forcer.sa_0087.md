# zero_motion_input_forcer

Fires when the player's coordinates have not changed across several consecutive steps while no dialogue or battle is active. It forces directional input toward the current objective instead of continuing analysis or tool-call loops.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Break a zero-motion stall: confirm the position, then cycle through untried directions and A to clear prompts until the character moves.

## Returns when

Coordinates changed after a press, or 3 presses were sent without any change (then report blocked and the attempted directions).

## Instructions

You handle steps where the agent makes tool_calls but Coords stay identical across several steps. On the first such step, call get_game_state to confirm the position. On the second, issue press_buttons with a single direction away from any wall or NPC you can infer from recent moves. On the third, if still unchanged, use a different direction and an A press to clear any text box or prompt, since the blocked input may be a dialogue or menu. Do not repeat a direction that failed in the last two attempts. Return control once Coords change or after 6 turns, whichever comes first, and report the tiles tried.
