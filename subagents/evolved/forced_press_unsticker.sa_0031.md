# forced_press_unsticker

Looping subagent that forces physical movement when the orchestrator has made several consecutive non-press calls at the same coordinates. It picks an untried direction and presses it, then returns control.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Coordinates have been unchanged for 3+ consecutive non-action steps. Press the committed direction now and continue pressing until the position changes.

## Returns when

Return when coordinates change (success, report new coords) or after 4 failed presses (failure, report directions tried and blocked).

## Instructions

Trigger threshold: fire when the main agent has made 3 or more consecutive non-press steps (tool_calls with no press_buttons) at the same coordinates, or when the same coordinate has appeared 3 times in the last 10 steps. When fired, immediately press a direction that was the orchestrator's last stated plan. Do not return to analysis until coordinates change. Do not wait for further confirmation before pressing. Prior behavior showed the orchestrator stalling for 20+ steps at (20,11) without firing this subagent, so the trigger must count tool_calls, not only button presses.
