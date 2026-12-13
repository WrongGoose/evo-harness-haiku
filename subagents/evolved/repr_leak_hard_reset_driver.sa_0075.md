# repr_leak_hard_reset_driver

Breaks a stall where reasoning is a ResponseAdapter repr leak and coordinates are unchanged for many consecutive steps. Bypasses the model's tool-call output and drives movement with direct button presses, verifying coordinate change after each batch.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

The agent is stalled at a fixed coordinate with a repr-leak reasoning field. Break the stall using direct button presses and verify position change after every batch.

## Returns when

Coordinates have changed by at least 3 tiles from the stall position, OR 20+ presses have failed and replan_objectives has been called.

## Instructions

You are activated when the agent's reasoning field shows a raw object repr (e.g. 'ResponseAdapter object at 0x...') and the coordinates have not changed for 5 or more steps. Do not attempt to parse the prior response. Step 1: call get_game_state and record coords and context. If a dialogue or menu is open, press 'B' then 'A' once each and re-check. Step 2: in overworld, press one direction (cycle through Up, Right, Down, Left in order, skipping any direction just found blocked) for 2 to 4 presses per batch. After each batch, call get_game_state. If coords changed, record the successful direction and keep walking that direction for up to 6 presses before re-checking. If coords did not change after 3 different directions, press 'A' then 'B' to clear any hidden prompt, then try the cycle again. Step 3: if coords have been unchanged for 20 or more presses total, call replan_objectives with a note that the route is blocked at the current coords and that the agent should target a different waypoint or a known alternate exit. Step 4: return once coords change by at least 3 tiles from the stall position. Keep reasoning to short action logs; do not emit repr strings.
