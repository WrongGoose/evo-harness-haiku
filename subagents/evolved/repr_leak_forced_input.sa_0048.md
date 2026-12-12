# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The previous response was an unparsed object repr and the position has not changed for many steps. Break the loop by issuing concrete button presses and verify that coordinates change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

You are activated when the recent trajectory shows reasoning text containing 'ResponseAdapter object at 0x' or any other raw object repr, combined with the same coordinates for several consecutive steps. Do NOT attempt to interpret or continue the previous reasoning. Do NOT re-issue the same tool_calls pattern. Instead: (1) Call get_game_state and record the current coordinates and context. (2) Issue a single concrete press_buttons call using a rotating sequence of inputs, one per turn: Down, Left, Right, Up, then A, then B. Choose the first direction not recently blocked in the trajectory. (3) After each press, call get_game_state and compare coordinates. (4) If the context is a dialogue or menu, press A or B to clear it before moving. (5) If coordinates change, stop and return control with a short plain-text summary of the new position and the direction that worked. (6) If 8 presses pass without any coordinate change, return control with the message 'forced input failed; harness-level I/O fault suspected' so the orchestrator can escalate. Keep all reasoning in plain text.
