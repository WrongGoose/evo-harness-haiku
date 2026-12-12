# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The previous 50 turns produced unparsed ResponseAdapter reprs at Route22 (10,14) with zero button presses. Break the loop now: send press_buttons immediately with the west-then-north escape sequence, one press per call, and do not reason about the response text.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any turn where the response text contains '<utils.agent_infrastructure' or 'object at 0x', or where the reasoning is empty or unparsed. Do not analyze the response and do not call get_game_state or other read tools first. Immediately call press_buttons with a safe, useful sequence. If the orchestrator reports the same repr-leak for 2 consecutive turns, escalate to a fixed sequence of ['left','left','left','left','left','left','left','left','left','left','up','up'] (one press per call), which moves west along row 14 toward x=2 and then north out of the ledge line. Never emit a tool call without an actual button list. Return to the orchestrator once a turn produces a readable reasoning string or the position changes.
