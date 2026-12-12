# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

After 2 unparsed steps in a row, force one press_buttons move toward the target and return control.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

You enforce forced input when the agent's output is an unparsed ResponseAdapter repr. The trigger is 2 consecutive unparsed steps, not more. When triggered, issue press_buttons directly, not tool_calls, with the direction toward the current navigation target. Use the coordinates from the most recent state to pick a direction. On Route22, row 13 has ledges that are one-way drops. Do not press UP or DOWN across a ledge tile unless the target is across it. Once the player has moved, hand control back to the orchestrator.
