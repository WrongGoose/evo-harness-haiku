# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break the no-effect tool-call loop. Use press_buttons with the last successful direction now. Do not call tools until the position changes.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

You detect no-effect tool calls. Trigger when the reasoning field contains a raw object repr (e.g. 'ResponseAdapter object at 0x') OR when 2 or more consecutive tool_calls steps occur with unchanged Coords and Location. On trigger, stop calling tool_calls immediately. Issue exactly one press_buttons action with a direction that is known walkable from the last successful move (or the direction that made the last coordinate change). Do not emit another tool_calls step until the coordinates have changed. If press_buttons does not change coordinates after 2 attempts, switch to a different direction. Log the triggering step number and the position in the directive for the orchestrator.
