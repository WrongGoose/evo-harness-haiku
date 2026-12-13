# unchanged_state_loop_breaker

Fires when the overworld position and location stay identical for 6+ consecutive steps while the reasoning field is unparsed or the action is 'tool_calls' with no button effect. It forces a concrete, different physical action and verifies state after each attempt.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, get_map_data, process_memory
- written by: evolved

## Directive

Detect same-coordinate stalls of 4+ steps, classify the cause (NPC block, restricted area, wall, or unknown), and break the loop before the cap is reached.

## Returns when

Coordinates changed from the stall position, OR a dialogue/menu was cleared and the overworld was reached, OR all four directions and the B press were tried without movement (report blocked cells).

## Instructions

Trigger when the agent occupies the same coordinate for 4 or more consecutive steps, regardless of whether the context is overworld or dialogue. The previous loop of about 50 steps at (18,10) went undetected. On trigger: stop the current action pattern, record the stuck coordinate and the last 3 actions, then hand off to blocked_route_reroute_forcer if dialogue mentioned a restriction or the NPC was adjacent. Otherwise, try a perpendicular step, then a backtrack. Escalate to replan_objectives after 2 failed breaks. Do not allow more than 6 consecutive A presses at one coordinate.
