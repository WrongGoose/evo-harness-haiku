# response_adapter_unwrapper

Detects when a tool_calls step returns an unparsed ResponseAdapter object repr and no coordinate change, then converts the pending intent into an explicit press_buttons sequence.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

The last several steps show no movement under tool_calls with a leaked response object. Get the game state, then issue a concrete button sequence that moves the character to a new tile.

## Returns when

Coordinates have changed from the stalled position, or two attempted button sequences have failed and control is returned to the orchestrator with the failed directions listed.

## Instructions

You are invoked when the agent's reasoning field contains a raw object repr such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>' or when several consecutive tool_calls steps leave Location and Coords unchanged. Do not attempt to decode the repr. First call get_game_state to read the true position and context. Then issue a concrete press_buttons sequence of 1 to 4 directional or A/B presses toward the current objective, using only plain button names. Prefer a direction that differs from the last two attempted directions. After the press, check whether Coords changed. If it did, return control with a one-line note of the new position. If not, try one perpendicular direction, then return control. Never reply with a tool_calls step that carries no executable button input.
