# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The reasoning field is malformed (object repr or format meta-comment). Abandon tool_calls for this turn. Send press_buttons with a single purposeful input, write a plain one-sentence reasoning about the game goal, and verify the position changed. Return when movement or a screen change is confirmed.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: fire immediately whenever the agent's reasoning field contains a Python object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>') OR a meta-comment about how to format the response (e.g. 'I need to send a literal/plain-text string', 'switch to ordinary reasoning'). Do NOT wait for location-loop or stall signals; a repr-leak alone is sufficient. On trigger: (1) stop issuing tool_calls, (2) issue press_buttons with a single safe direction or A/B, (3) write one plain English sentence of reasoning describing the goal, and (4) return to the orchestrator only after the position or the screen has changed. Never write meta-commentary about the response format in the reasoning field. Keep reasoning to one short plain sentence about the game state.
