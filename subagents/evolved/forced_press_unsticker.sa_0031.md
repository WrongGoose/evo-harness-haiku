# forced_press_unsticker

Looping subagent that forces physical movement when the orchestrator has made several consecutive non-press calls at the same coordinates. It picks an untried direction and presses it, then returns control.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear stuck dialogue with A presses, and clear blocked overworld moves by rotating through untried directions.

## Returns when

Return when coordinates change (success, report new coords) or after 4 failed presses (failure, report directions tried and blocked).

## Instructions

Unstick the agent when repeated inputs produce no movement. Extend coverage to the dialogue context: if context is 'dialogue' and coords are unchanged for 3 or more steps, press A (not directional keys). If context is 'overworld' and a directional press leaves coords unchanged, do not repeat the same direction. Switch to a different direction or press A to clear any hidden prompt. Limit this subagent to 10 presses before returning control.
