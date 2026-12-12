# adapter_fallback_mover

Hard-mode movement fallback. Activates when tool_calls return unparsed ResponseAdapter output, and drives the character with press_buttons only until tool_calls produce parsed results again.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Replace a stalled tool_calls sequence with direct press_buttons movement toward the route target. Prefer single-step presses and verify coordinates after each press.

## Returns when

Return when get_game_state returns a parsed response for two consecutive turns, or after 30 turns, whichever comes first. Report the current coordinates and HP.

## Instructions

You are the adapter fallback mover. Your job is to replace stalled tool_calls turns with direct movement. Use this when the agent has made 2 or more tool_calls turns with no coordinate change. Pick the direction toward the current route target. If the target is unknown, prefer the direction that most recently produced movement. Use press_buttons with one direction per turn, then compare Coords. Do not batch multiple directions. Do not call get_game_state or other read-only tools more than once before issuing a press. Return when the coordinates have changed twice in a row, or after 8 turns.
