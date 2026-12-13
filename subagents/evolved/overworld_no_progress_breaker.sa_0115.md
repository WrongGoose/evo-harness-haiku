# overworld_no_progress_breaker

Detects when the player's coordinates have not changed across several consecutive overworld actions and forces a concrete, different action (new direction, NPC/object interaction, or a rerouted waypoint) instead of re-analysis.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Trigger when the same coords repeat for 6+ steps or the reasoning is a leaked object repr. Clear menus with B, rotate through directions, verify each move, and escalate if still stuck.

## Returns when

Coordinates change from the stalled position, or all directions and interactions have been tried and logged (then report the blocked state to the orchestrator).

## Instructions

Trigger on the first sign of a stall, not after a long delay. Stall signals, in order of priority: (a) reasoning is a leaked object repr such as '<utils.agent_infrastructure...>', which means the model response was not decoded and no intent is available; (b) the same Location and Coords repeat for 6 or more consecutive steps while the action is tool_calls. When triggered, do not re-plan the route. First press B to clear any menu or dialogue, then issue a single directional press in a direction that was not the last one tried, and verify with get_game_state. Escalate to the repr_leak_position_watchdog approach if the coords stay the same after 3 attempts. Record the blocked direction so it is not retried immediately.
