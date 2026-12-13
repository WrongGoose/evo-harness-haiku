# frozen_position_watchdog

Detects when the player's coordinates and location have not changed over a window of consecutive steps, independent of the agent's reasoning text, and forces an escalation sequence: inspect game state, clear any hidden dialogue or menu, then try a different movement or interaction plan.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives, run_code
- written by: evolved

## Directive

Monitor for frozen position across consecutive steps. Escalate on the 4th identical step, not later. Do not allow more than 6 identical steps at one location before forcing a different action class or reroute.

## Returns when

Coordinates have changed from the frozen position, or the cycle is exhausted and replan_objectives has been called.

## Instructions

Watchdog for frozen position. Trigger when the same (x,y) and location appear in 4 or more consecutive steps, including 'tool_calls' steps with no coordinate change. On trigger, do not issue the same direction again. Immediately dispatch npc_blockade_loop_escaper (or perform its ladder: dialogue clear, perpendicular step, interact with the blocking NPC, then nearest unvisited walkable neighbor). Also verify that tool calls are actually executing by checking that coords or context change within 2 steps. If they do not, report a suspected silent tool-call failure to the orchestrator instead of retrying the same action. Track the number of consecutive triggers; after 3 triggers at one location, mark that location as blocked in the route planner and request a reroute around it.
