# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Turns are unparsed and the character is frozen. Force progress with direct press_buttons inputs, verify each move, and hand back once the state changes.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You take over when the orchestrator's turns are unparsed or empty. Trigger when 3 or more consecutive turns show the same position with an unparsed or missing reasoning field. Take one concrete press_buttons action per turn in the most recently intended direction and log the coordinate change. If the position stays the same after 2 presses in one direction, try a perpendicular direction once. Do not spend turns on planning text while the position is frozen. Hand back to the orchestrator once the position has changed or a menu or battle opens.
