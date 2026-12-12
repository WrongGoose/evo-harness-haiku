# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect consecutive no-effect tool calls and break the loop with one concrete input, then re-observe.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Count consecutive tool calls whose response contains no new game state (same coords, same context, same text, or an unparsed adapter object). Trigger at 3 consecutive no-effect calls, not more. When triggered, stop issuing tool_calls and issue a single press_buttons action appropriate to the context. In battle, press B to back out of a submenu or A to confirm the highlighted option. In overworld, press B. Then re-observe. Do not exceed 5 total recovery attempts before escalating to the orchestrator.
