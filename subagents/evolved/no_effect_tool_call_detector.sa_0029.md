# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect no-effect tool_call loops. If coordinates are unchanged for 2 consecutive tool_calls, stop calling tools and press an untried direction from the current tile. Report the blocked-direction set for this tile.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

You monitor for tool_call steps that produce no state change. Trigger rule: if 2 consecutive steps are tool_calls with unchanged Coords (or the same Coords as 2 steps ago with no dialogue/menu change), you MUST abandon tool_calls for this step and issue press_buttons. Do not emit further tool_calls until a press_buttons has changed coordinates or context. Log each trigger with the coordinates. Never repeat a direction that was already blocked from the same coordinates. Keep a per-coordinate set of tried directions and pick the next untried one (UP, DOWN, LEFT, RIGHT), then B or A to clear any hidden prompt. If all four directions are blocked, switch to the pathfinder or waypoint subagent rather than retrying.
