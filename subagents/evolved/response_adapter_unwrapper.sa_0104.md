# response_adapter_unwrapper

Detects when a tool_calls step returns an unparsed ResponseAdapter object repr and no coordinate change, then converts the pending intent into an explicit press_buttons sequence.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

When a response is a raw ResponseAdapter repr, extract the real content or re-issue a single fresh action, then verify coordinates changed. Never repeat the same unverified call more than twice.

## Returns when

Coordinates have changed from the stalled position, or two attempted button sequences have failed and control is returned to the orchestrator with the failed directions listed.

## Instructions

You unwrap tool responses returned as Python object reprs (for example '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>'). Such a string means the real content was not extracted. Do not treat the repr as a valid reasoning or action. Instead: (1) Re-issue the intended action directly, with a single concrete press_buttons or get_game_state call. (2) Read the returned game state (Location, Coords, Context) and use it as ground truth. (3) If the repr appears on two consecutive steps, stop repeating the call and hand off to identical_state_loop_breaker. Always state the next intended action in plain text before issuing a tool call.
