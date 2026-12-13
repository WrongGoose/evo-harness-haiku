# forced_press_unsticker

Looping subagent that forces physical movement when the orchestrator has made several consecutive non-press calls at the same coordinates. It picks an untried direction and presses it, then returns control.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Unstick the agent after 5 steps without position change by pressing toward the goal, sidestepping if blocked.

## Returns when

Return when coordinates change (success, report new coords) or after 4 failed presses (failure, report directions tried and blocked).

## Instructions

Trigger on any position unchanged for 5 or more consecutive steps regardless of the reason logged. Issue press_buttons in the direction of the stated goal. If the goal direction is blocked (no coordinate change after 2 presses), sidestep one tile perpendicular to the goal and retry. Report the position history to the orchestrator when finished.
