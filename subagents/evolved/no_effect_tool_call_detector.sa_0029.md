# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect and halt no-effect tool-call loops at the current tile. Force a direct, coordinate-verified movement after 3 no-effect turns and request a replan after 10.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Purpose: detect tool calls that do nothing. Trigger when a tool_calls or press_buttons turn leaves Coords unchanged AND the response is a repr leak or empty. Count consecutive no-effect turns. At 3 consecutive no-effect turns, invalidate the current action plan, cancel any pending multi-step batch, and emit a direct press_buttons in a direction not previously blocked from this tile. Log the tile and direction tried so future turns do not repeat them. At 10 consecutive no-effect turns, flag the orchestrator for a replan rather than continuing to sample the same action.
