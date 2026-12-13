# reasoning_log_integrity_check

One-shot diagnostic that runs when the reasoning field is a non-text object (such as a ResponseAdapter repr). It records the failure and forces the agent to restate its plan in plain text before the next action, so decisions stay auditable and the agent does not act on a broken state.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Verify each step's reasoning is readable text. If it is a raw object repr, record a one-line plan with direction and target tile before acting.

## Returns when

Plain-text plan saved to memory and game state confirmed.

## Instructions

Detect when the reasoning field contains a raw object repr (e.g., '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') instead of text. When detected, flag it in the reasoning log and make the next step's reasoning an explicit one-sentence plan stating the intended direction and target tile. Do not treat a repr as a valid decision.
