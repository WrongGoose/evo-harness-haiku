# adapter_response_recovery

Detects when a tool_calls result is an unrendered object (e.g. 'ResponseAdapter object at 0x...') or has no state change, and forces a switch to a direct press_buttons action with a concrete single-step input.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

A tool response came back unparsed. Recover the game state with get_game_state, make one safe input to re-sync, and return to the orchestrator if the failure repeats.

## Returns when

Coords changed from the frozen position, or 6 turns elapsed with a failure report listing attempted directions.

## Instructions

Trigger immediately when a tool call's response is a raw object repr (e.g. 'ResponseAdapter object at 0x...') or otherwise unparsed, rather than game state or a text result. Do not retry the same tool call more than once. After one failed retry, switch to a different observation tool (get_game_state) and then issue a press_buttons action that is known to be safe for the current context (in battle: B or A on a known menu option; in overworld: a no-op such as a single A or B press). Record in the attempt ledger that the call format failed. If three consecutive adapter responses occur, return control to the orchestrator with a status of 'adapter_failure' instead of continuing.
