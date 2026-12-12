# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Stall detected (5+ turns with no input). Press a direction that has not just failed, avoiding any ledge direction that was blocked twice.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger when 5 or more consecutive turns produce no press_buttons action. Output press_buttons on the next turn, using the walkable direction (per the ASCII map) that is not blocked by a ledge or a previously failed UP/DOWN/LEFT/RIGHT from the current cell. Ledge rule: UP from below a ledge is blocked, so do not repeat UP after two failures at the same cell. Choose RIGHT, LEFT, or DOWN instead. Return to normal control once the position has changed.
