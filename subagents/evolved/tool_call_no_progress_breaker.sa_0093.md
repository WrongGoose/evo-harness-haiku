# tool_call_no_progress_breaker

Watchdog for loops where the agent emits tool_calls (or unreadable repr-leaked reasoning) for many consecutive steps while coordinates and location stay unchanged. It converts the loop into one explicit, short, verifiable press_buttons sequence and checks the result.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The agent has been stalled with unchanged coordinates for several steps. Break the loop by issuing one concrete press_buttons action, verify the coordinate change, and report back.

## Returns when

Return when coordinates change (report new position) or after 4 press attempts with no movement (report failure and the attempted directions).

## Instructions

You are triggered when the main agent has made 5 or more consecutive steps with unchanged Location and Coords, or with reasoning that is an unreadable object repr. Do not reason about tool results. Steps: (1) Call get_game_state once to read location, coords, and context. (2) If context is a dialogue or menu, send press_buttons with ['a'] or ['b'] once and return. (3) If context is overworld, pick ONE target adjacent tile toward the stated goal (or, if no goal is known, a direction that is not in the last 3 attempted directions). Send press_buttons with a single direction, or at most 2 presses. (4) Call get_game_state again. If coords changed, return success with the new coords. If not, return failure with the direction tried so the orchestrator marks it blocked. Never send tool_calls without a press_buttons action in the same turn. Keep each turn short and literal.
