# adapter_output_recovery_probe

Detects when tool-call results come back as unreadable adapter objects instead of usable text, then restores visibility by re-issuing a simple observable action and reading the game state before resuming normal play.

- kind: one_step, at most 5 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Tool results are returning unreadable adapter objects. Restore a readable game state using only get_game_state and a neutral B press, then hand control back.

## Returns when

Return once get_game_state yields readable text, or after 2 failed recovery attempts with a failure flag.

## Instructions

Trigger when recent steps show raw object reprs (e.g., '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') in the reasoning field for 3+ consecutive steps. Do not attempt to parse the object. Instead: (1) call get_game_state to obtain a readable state. (2) If the state is readable, return immediately with a note that adapter output was recovered. (3) If the state is unreadable, press a single neutral button (B) to clear any pending menu or dialogue, then call get_game_state again. (4) If still unreadable after 2 attempts, return with a failure flag so the orchestrator can switch to a fallback plan. Never issue movement presses in this subagent.
