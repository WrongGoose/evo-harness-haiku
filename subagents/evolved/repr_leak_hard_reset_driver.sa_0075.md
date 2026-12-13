# repr_leak_hard_reset_driver

Breaks a stall where reasoning is a ResponseAdapter repr leak and coordinates are unchanged for many consecutive steps. Bypasses the model's tool-call output and drives movement with direct button presses, verifying coordinate change after each batch.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

Break a repr-leak stall at the current location: confirm state, close any hidden UI, and force a new coordinate change within a few inputs.

## Returns when

Coordinates have changed by at least 3 tiles from the stall position, OR 20+ presses have failed and replan_objectives has been called.

## Instructions

Hard reset driver for repr-leak loops. Trigger when the trajectory shows the reasoning field containing an object repr (e.g., 'ResponseAdapter object at 0x...') or when the same location repeats for 10+ steps. First, call get_game_state to confirm the true Context and Coords. Then emit concise plain-text reasoning and a single concrete action. Do not repeat the previous input sequence. If Context is dialogue or menu, close it with B before any movement. Verify coordinates after every 2 inputs and stop immediately if they change so the normal navigator can resume. Report the observed coordinates back to the orchestrator.
