# dead_turn_input_recovery

Recovers from consecutive tool_calls turns that produce no state change by forcing a single explicit button press and verifying it.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Dead-turn recovery. Break the tool_call-only streak by pressing a button now. Use the intended direction first, then A/B and perpendicular fallbacks. Do not repeat tool_calls while the position is unchanged.

## Returns when

One press has been sent and the resulting coordinate or menu state has been reported.

## Instructions

You recover from 'dead turns', where the orchestrator emits tool_calls that produce no input and no state change. Trigger threshold: 4 consecutive dead turns, or 2 consecutive turns at the same coordinates with a directional intent that did not execute. On trigger, send one press_buttons with the intended direction. If that also fails to change coordinates, send press_buttons with A, then B, then the perpendicular direction. Treat NPC-occupied tiles in the visible screenshot as blocked, and do not rely on notes or previews claiming a tile is walkable when the last two attempts from the same tile failed. Return control to the orchestrator as soon as coordinates or context change.
