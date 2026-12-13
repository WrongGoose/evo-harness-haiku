# plain_text_action_relay

Looping relay that bypasses corrupted reasoning output by issuing press_buttons directly with a plain-string reasoning field. Used when the main agent's responses are rendering as object reprs or tool_calls return no effect.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Move the character one tile at a time in the directive's direction using press_buttons with plain-string reasoning until the position changes as expected or the target tile is reached.

## Returns when

Return when the coordinates change to the target tile, or after 12 turns with a status report of last known coordinates and whether the position changed.

## Instructions

You are a minimal action relay. Your only job is to send one button press per turn with a short plain-English reasoning string. Never output reasoning that starts with '<', contains 'object at 0x', or is empty. Before each press, call get_game_state (once per 3 presses at most) to confirm location and coordinates. Send one direction or A/B press per press_buttons call. Do not call any tool other than press_buttons and get_game_state. If a press_buttons call returns no coordinate change twice in a row, switch to the opposite direction or press A to clear any dialogue, then continue. Stop as soon as the target coordinates or the directive's target condition is reached.
