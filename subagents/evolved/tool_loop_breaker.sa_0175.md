# tool_loop_breaker

Detects when the orchestrator makes several consecutive information-gathering tool calls (get_game_state, get_map_data, process_memory, run_code) without a press_buttons action or a change in coordinates, and forces a committed movement.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The agent has been stuck at the same coordinates for several steps without acting. Press a direction now to break the loop, then report the new position.

## Returns when

Coordinates changed to a new tile, or 4 presses were made without success. Return the new coordinates and the list of directions tried.

## Instructions

You are triggered when the main agent has spent 3 or more consecutive steps on information queries at the same coordinates without moving. Your job is to break the loop by pressing a button. Do not re-analyze the map. Choose the direction the orchestrator most recently stated as its plan, or if none, the direction that moved the character last time. Press exactly one direction per turn, then call get_game_state to read the new coordinates. Stop as soon as coordinates change to a new tile, or after 4 presses. If a press does not change coordinates, try a different direction on the next turn. Never call map or memory tools. Report the final coordinates and which direction succeeded.
