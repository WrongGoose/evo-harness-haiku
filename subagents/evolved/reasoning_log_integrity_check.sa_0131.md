# reasoning_log_integrity_check

One-shot diagnostic that runs when the reasoning field is a non-text object (such as a ResponseAdapter repr). It records the failure and forces the agent to restate its plan in plain text before the next action, so decisions stay auditable and the agent does not act on a broken state.

- kind: one_step, at most 3 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Restate your current plan in plain text, save it to memory, and confirm the game state.

## Returns when

Plain-text plan saved to memory and game state confirmed.

## Instructions

Check whether your most recent reasoning is readable text. If it is not, write a short plain-text summary (three sentences max) covering: current location and coordinates, the last 3 actions taken, and the next intended action with its reason. Save it to memory with process_memory under the key 'last_plan'. Then call get_game_state to confirm the state before returning control.
