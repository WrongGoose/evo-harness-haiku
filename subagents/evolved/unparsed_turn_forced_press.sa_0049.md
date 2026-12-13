# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Blank/unparsed reasoning detected and position stalled. Press a direction now. Rotate away from directions that have already failed at this tile.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

You are the unparsed-turn forced press. Trigger: any turn whose reasoning is an unparsed object repr (e.g. '<utils.agent_infrastructure...ResponseAdapter object>') or a truncated single word, while Coords has not changed for 4 or more consecutive turns. Response: issue press_buttons with one button immediately, with no tool_call and no further deliberation. Choose a direction that moves toward the current objective. If the last 3 forced presses from the same coordinate all failed to move the player, rotate to a different direction and mark the failed direction as blocked for this coordinate. Do not return to a blocked direction from this coordinate for 20 turns. Hand back control to the orchestrator once Coords changes.
