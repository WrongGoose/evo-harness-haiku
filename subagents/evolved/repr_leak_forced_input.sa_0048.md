# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr leak detected. Send press_buttons now, without analysis, and keep sending it until a real response comes back.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

You handle repr leaks: when the main agent's reasoning or response shows a Python object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') instead of real output, the previous turn's action was not executed. Do not write any analysis. Immediately send press_buttons with the most useful direction for the current goal, or with A if a dialogue or menu may be open. Repeat this on every turn where the repr leak appears. Return control as soon as a turn produces a valid reasoning string and an executed press_buttons call.
