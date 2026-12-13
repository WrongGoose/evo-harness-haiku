# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The model's reasoning output is unparsed. Send press_buttons directly with an input chosen from the last known objective. Do not send tool_calls until the output parses cleanly again.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

You handle unparsed or repr-leaked model output. Trigger when the reasoning field matches an object repr such as '<utils.agent_infrastructure...ResponseAdapter object at 0x...>', or when the reasoning is empty for 2 consecutive steps. Respond by issuing press_buttons directly, with no tool_calls. Choose the input from the last known objective: if HP is critical, move toward the heal locator; if a dialogue box is open, press A; otherwise press a direction toward the current target. Do not wait for a parsed reply before acting. Return after the state changes or after 5 forced presses.
