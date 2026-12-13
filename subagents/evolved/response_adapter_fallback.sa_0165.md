# response_adapter_fallback

Detects when the agent's tool responses or reasoning are leaking raw Python object reprs (for example 'ResponseAdapter object at 0x...') and re-requests state in plain form before any further planning.

- kind: one_step, at most 2 turns
- tools: get_game_state, process_memory
- written by: evolved

## Directive

Reasoning output is corrupted. Refresh the game state in plain form, save it, and resume with one concrete action.

## Returns when

Return once a clean state has been retrieved and saved.

## Instructions

Trigger when the reasoning or the latest tool output contains the literal text 'ResponseAdapter object at' or any other '<... object at 0x...>' repr. Call get_game_state to obtain a fresh plain-text state. Save the current location, coordinates, and the last confirmed-good action to process_memory. Do not interpret the raw repr. Return the clean state to the orchestrator and recommend that the next action be a single press_buttons rather than a multi-step plan until the repr leak clears.
