# dialogue_loop_breaker

Breaks out of dialogue or text-box loops where the orchestrator's tool calls are not advancing the game. Sends raw button presses only.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

If dialogue at the same coordinates has repeated for 4+ steps, stop advancing text. Press B to exit, move away from the trigger tile in a new direction, and confirm the coordinates changed.

## Returns when

Context is not 'dialogue' for two consecutive get_game_state checks, OR 30 turns elapsed (report stuck).

## Instructions

Dialogue loop breaker. Trigger: the same Location and Coords appear with Context 'dialogue' for 4 or more consecutive steps, or the agent alternates between two tiles with dialogue/overworld for 6 or more steps. Do not keep issuing A/advance inputs once the trigger fires; that is the loop. Immediately press B to cancel the dialogue (up to 3 presses, checking context after each). Then hand off to dialogue_trap_escaper for the directional escape, or perform it yourself: move in a direction that does not return to the trigger tile, and verify coordinates changed. Record the trigger coordinates and successful escape direction in memory. Never issue more than 2 consecutive identical advance presses without checking whether the state changed.
