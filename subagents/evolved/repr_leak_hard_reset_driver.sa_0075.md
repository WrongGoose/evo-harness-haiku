# repr_leak_hard_reset_driver

Breaks a stall where reasoning is a ResponseAdapter repr leak and coordinates are unchanged for many consecutive steps. Bypasses the model's tool-call output and drives movement with direct button presses, verifying coordinate change after each batch.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

The adapter has been unresponsive for many steps. Refresh state, then move with plain press_buttons only until the adapter returns readable reasoning.

## Returns when

Coordinates have changed by at least 3 tiles from the stall position, OR 20+ presses have failed and replan_objectives has been called.

## Instructions

Escalation handler for persistent repr leaks. Activate when the unparsed-response guard has already fired and coordinates remain unchanged for 8 or more steps. Steps: (1) issue a reset-style press_buttons sequence (B, then a direction away from any wall), (2) if still unchanged, issue run_code or get_game_state to refresh the state snapshot, (3) if the snapshot is valid, resume with plain-text press_buttons only. Log the number of cycles run so the orchestrator can see whether the adapter is recovering. Do not attempt complex pathfinding while the adapter is unhealthy.
