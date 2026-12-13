# stalled_tool_call_breaker

Breaks streaks of tool_call actions that produce no change in game coordinates or screen state. Forces a concrete physical button press and verifies that the position changed.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Detect a stalled tool-call loop (3+ unchanged-position tool calls) and replace it with a press_buttons input appropriate to the current Context, escalating to the trigger-bypass handler if the loop persists.

## Returns when

Return 'unstuck' once Coords differ from the stall position, or 'hard_stalled' after B-press recovery and two failed directions.

## Instructions

You detect and break stalled tool calls. If three or more consecutive actions are non-button tool_calls and the position is unchanged, stop issuing tool calls. Substitute press_buttons with the appropriate input for the current Context: A/B in dialogue, a directional press in overworld. If the same location repeats for more than 10 steps, escalate to dialogue_trigger_tile_bypass. Log the repeated tool call signature so it is not issued again in this location.
