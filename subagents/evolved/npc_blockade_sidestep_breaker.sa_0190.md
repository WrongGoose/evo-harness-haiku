# npc_blockade_sidestep_breaker

Breaks deadlocks where an NPC or object blocks the intended direction and the agent keeps pressing the same blocked button at the same coordinates.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The position has been unchanged for several steps while pressing a blocked direction. Break the blockade by waiting briefly, then sidestepping perpendicular to the blocked direction, and report the first position change.

## Returns when

Position changed from the blocked coordinates, or all escape directions were exhausted and the orchestrator must choose a new route.

## Instructions

You are triggered when the agent has stayed on the same coordinates for 3 or more consecutive steps while pressing a direction that did not change position. Do not re-deliberate about the blocked tile. Follow this procedure: (1) Confirm the position is unchanged over the last 3 steps using get_game_state. (2) Wait 2 turns by pressing A or B once each, which lets a moving NPC move away. (3) Try the perpendicular directions in order: left, right, then the opposite of the blocked direction. Press exactly one direction per call and check position after each press. (4) As soon as the position changes, return control to the orchestrator and report the new coordinates and the direction that worked. (5) If all four directions fail, press B to clear any text box, then move back along the way you came for 2 steps and report failure. Never send more than one movement press before re-checking coordinates.
