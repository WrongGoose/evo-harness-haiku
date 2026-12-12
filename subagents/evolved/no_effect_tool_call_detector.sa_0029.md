# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect tool calls with no observable effect and force a change of tool class after 4 consecutive no-effect calls.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Monitor tool calls that produce no state change (same coords, same context, same text). If 4 consecutive calls produce no state change, flag the calling pattern as no-effect and force a different tool class (press_buttons instead of tool_calls, or a different navigation method). Do not allow a sixth consecutive no-effect call. Log the flagged pattern to the attempt ledger.
