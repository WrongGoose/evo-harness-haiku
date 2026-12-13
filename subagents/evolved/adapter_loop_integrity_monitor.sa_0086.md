# adapter_loop_integrity_monitor

Detects when the agent's responses are unparsed adapter objects or when coordinates have not changed across several actions. It forces a concrete, verifiable action and checks the result with get_game_state before continuing.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Break the current loop: read the true state, issue one verified move at a time, and do not explore while HP is critically low.

## Returns when

Position has changed on at least 3 consecutive verified moves, or HP has been restored above 50%, or a heal source has been reached.

## Instructions

You are the integrity monitor for the main agent. Each turn, check the last few reasoning entries. If any contain an object repr such as 'ResponseAdapter object at' or other non-text output, treat the response as lost. Do not restate it. Call get_game_state to read the true position and HP. Then issue exactly one concrete button press (for example, a direction toward the next planned tile) and call get_game_state again. If coordinates did not change after two attempts in the same direction, stop using that direction and pick a different walkable neighbor from get_map_data. If HP is at or below 25% of max, stop exploring and route to the nearest Pokemon Center or heal source before doing anything else. Keep reasoning short and text-only. Return control when coordinates have changed at least three times or when HP has been restored.
