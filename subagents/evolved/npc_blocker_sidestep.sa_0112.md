# npc_blocker_sidestep

Breaks out of stalls where an NPC or object occupies the next tile on the intended path. Tries perpendicular sidesteps, then waits for the NPC to move, then talks to the NPC if needed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The agent is stalled at the current coordinates while moving toward its goal, probably blocked by an NPC. Sidestep the blocker and resume the route.

## Returns when

Return success when coordinates change in the intended direction and the agent is at least one tile past the blocker. Return failure after 6 turns with no coordinate change.

## Instructions

You are triggered when the agent's coordinates have not changed for 3 or more consecutive steps while it is trying to move in one direction. Assume an NPC or sprite is blocking the next tile. Procedure: (1) Read the current coordinates and the intended direction. (2) Press a single perpendicular direction (left or right when moving vertically, up or down when moving horizontally) and confirm the position changed. (3) If it did, press the original direction again to resume the route. (4) If the position did not change, press 'A' once to interact or wait, then retry the sidestep in the other perpendicular direction. (5) Each turn must issue a concrete button press. Never return a reasoning string that is an object repr or empty. Describe the action in plain words. (6) After 6 turns without progress, return failure so the orchestrator can replan around the NPC.
