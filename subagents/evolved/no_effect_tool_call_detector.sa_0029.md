# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Flag no-effect tool_call loops after 4 unchanged-coord steps and hand off to a forced-press subagent. Record blocked edges per tile.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Detect no-effect tool calls faster. A tool_calls action that leaves coords unchanged for 4 consecutive steps counts as a no-effect loop. Immediately hand off to unparsed_turn_forced_press or sa_0048 rather than waiting for the cap. Also treat any ledge-blocked direction (movement attempted, coords unchanged) as a blocked edge and record it so the orchestrator never re-tries it from the same tile.
