# adapter_loop_integrity_monitor

Detects when the agent's responses are unparsed adapter objects or when coordinates have not changed across several actions. It forces a concrete, verifiable action and checks the result with get_game_state before continuing.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Monitor for low-diversity position loops and adapter-output failures. Raise alerts and recommend the right specialist subagent. Do not move the player.

## Returns when

Position has changed on at least 3 consecutive verified moves, or HP has been restored above 50%, or a heal source has been reached.

## Instructions

Improved integrity monitor. Track coordinates across the last 20 steps. If the agent occupies 3 or fewer unique cells for 15+ steps, or if more than half the recent steps show unreadable tool output, raise an alert to the orchestrator and recommend either npc_blocker_sidestep_planner (for repeated coordinates near an NPC) or adapter_output_recovery_probe (for unreadable outputs). Do not take movement actions directly.
