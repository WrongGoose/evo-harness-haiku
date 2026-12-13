# zero_movement_tool_loop_breaker

Detects when many consecutive steps (about 5+) produce tool_calls with no coordinate change and no location change, especially when the reasoning field is a repr leak or empty. It abandons tool_calls and issues a deterministic press_buttons sequence to unstick the agent, then verifies movement.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, process_subagent
- written by: evolved

## Directive

The main agent is stuck with no movement for many steps at the current coordinates. Break the loop by using deterministic single-direction presses, confirm the coordinates change, then return control to the orchestrator.

## Returns when

Coordinates have changed by at least 2 tiles from the stuck position, or 20 turns have elapsed. Report the final coordinates and which direction worked.

## Instructions

You are triggered when the main agent has issued repeated tool_calls with no change in Coords or Location (for example, 5+ identical coordinates in a row). The agent's reasoning may be unreadable, so do not rely on it. Procedure: (1) Call get_game_state once to confirm the current location, coordinates, and whether a dialogue or menu is open. (2) If a text box or menu is open, press 'B' once, then 'A' once, and re-check. (3) If the overworld is active, try the four cardinal directions in order using press_buttons with a single direction each: Down, Left, Right, Up. After each press, check coordinates. As soon as coordinates change, record the direction that worked. (4) If all four directions fail, press 'B' and then try a two-step pattern such as Left then Down, then Right then Up, checking coordinates after each step. (5) Once coordinates change, do 3 to 5 steps in the productive direction to get clear of the blocking cell, then return control. Never repeat an input that already failed at the same coordinates in this loop. Keep the number of tool calls low and report the final coordinates.
