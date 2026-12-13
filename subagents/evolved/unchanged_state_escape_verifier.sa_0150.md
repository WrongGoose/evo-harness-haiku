# unchanged_state_escape_verifier

Looping recovery subagent that activates when the overworld position has not changed for several consecutive steps or the reasoning field is a non-text object repr. It forces a concrete, verifiable movement and confirms it via get_game_state before returning control.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Coordinates have been unchanged for six or more steps. Stop repeating the same call. Press a direction not yet tried here and record the result.

## Returns when

Return when Coords differ from the starting Coords (movement confirmed) or after 12 failed direction attempts, reporting the blocked directions.

## Instructions

Escalate faster. If the same coordinates appear for 6 or more consecutive steps, stop calling tool_calls and act directly with a single press_buttons, choosing the direction not yet tried at that tile. If the response text cannot be read, do not treat the empty response as a successful action. Count it as a no-op and escalate. Also write a one-line reason with each action so the trace records the intent.
