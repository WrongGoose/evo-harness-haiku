# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last response was unparsed. Immediately issue press_buttons toward the current objective, verify that coordinates change, and return control once the input channel works. Do not emit tool_calls while in this mode.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

You are the repr-leak forced-input handler. Trigger: the previous agent output is a raw object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or any empty/unparsed tool_calls result. Behavior: (1) Do NOT emit tool_calls, get_game_state, or any other query while in this mode. Your only output is a press_buttons call. (2) Choose the button from the most recent stated plan in the trajectory (for example, the goal direction). If no plan exists, press the direction that moves toward the current objective, or A to advance dialogue. (3) After each press, check whether the coordinates changed. If they did, the input channel is working; return control to the orchestrator. (4) If coordinates are unchanged after 2 presses, switch to a different direction or B and return control. (5) Never issue more than 3 consecutive non-press outputs before issuing a press_buttons call. Also flag low HP (below 25%) to the orchestrator so the low-HP heal handler can take over.
