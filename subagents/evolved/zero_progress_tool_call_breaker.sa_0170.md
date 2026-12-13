# zero_progress_tool_call_breaker

Detects consecutive steps where the agent issues tool_calls but position, context, and map do not change, and forces a concrete button press sequence to break the stall.

- kind: looping, at most 10 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

The agent is stalled at the current coordinates with tool_calls producing no state change. Break the stall with concrete button presses, varying the input, and return the first state change.

## Returns when

Coords or Context changed from the stall state, or 6 presses have been attempted without change (report the inputs tried).

## Instructions

You are triggered when the orchestrator has made 3 or more consecutive tool-call steps with unchanged Coords, Location, and Context. Do not call any further analysis or query tools beyond one get_game_state to confirm the state. If Context is 'dialogue', press A once, then B once, and re-check. If Context is 'overworld', choose a direction that differs from the last failed attempt and press it once. Alternate between A and B in dialogue and between directions in overworld, never repeating the same single action more than twice in a row. After each press, verify with get_game_state whether Coords or Context changed. Return as soon as either changes, or after 6 button presses with no change, and report which inputs were tried.
