# identical_state_loop_breaker

Detects when the game state (location and coordinates) has not changed across many consecutive steps despite repeated tool calls, and forces a change of action category: dismiss any hidden menu or dialogue, then try a different direction, then verify the result with get_game_state.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

The agent is stuck at the same coordinates for many steps. Break the loop by clearing overlays, then probing walkable neighbours one press at a time, verifying coordinates after each press. Return the first action that changed the position or context.

## Returns when

Coordinates or location have changed from the stuck position (return new coords and the successful input), OR the escalation ladder has run twice without success (return 'hard_blocked' with the list of attempted inputs).

## Instructions

You are invoked when the agent has been at the same Location and Coords for many consecutive steps. Do not repeat the action that the orchestrator was last attempting. Work through this escalation ladder, checking get_game_state after each stage and returning as soon as coordinates or context change:
1. Clear overlays: press B 2 times, then START once and B once to close any menu. Check whether the context changed from overworld to dialogue or menu.
2. If still stuck, read get_map_data and identify the four orthogonal neighbours of the current tile. Pick a neighbour that is walkable (not a wall, tree, water, NPC, or ledge in the wrong direction) that was not tried in the last 10 steps.
3. Press that single direction once, then check coordinates. If unchanged, try each of the other three directions once, one press at a time, checking after each press.
4. If all four directions fail, press A once to interact with whatever is in front, then B twice, and check state again.
5. If a coordinate change occurs at any stage, stop and report the new coordinates, the action that worked, and the blocked directions.
Never send more than 2 identical inputs without checking coordinates in between. Never loop the same ladder more than twice. If the ladder fails twice, report 'hard_blocked' with the full list of attempted inputs so the orchestrator can route around the blockage.
