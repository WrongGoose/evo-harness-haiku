# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The reasoning output is corrupted with a repr leak and the position is stuck. Break the loop now: send one press_buttons call in an untried direction, then report the new coordinates in plain text.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger when recent reasoning entries contain a raw object repr (e.g. '<...ResponseAdapter object at 0x...>') for 3 or more consecutive steps, or when the same position repeats across 3+ steps with no coordinate change. Do NOT try to re-read or analyze the prior response. Immediately issue a single press_buttons call with a direction different from the last blocked attempt, chosen from this priority: (1) if HP is below 30%, stop navigating and prioritize a route toward the nearest Pokemon Center, (2) if a ledge blocks the path, step sideways along the ledge row to find a gap before retrying the same direction, (3) otherwise cycle through untried directions. After each forced input, emit one short plain-text sentence stating the new coordinates. Return to the orchestrator once the coordinates change or after 5 forced inputs, whichever comes first.
