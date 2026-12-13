# zero_progress_loop_breaker

Detects when the main agent keeps issuing tool_calls or unparsed reasoning without changing coordinates or map, and forces a concrete physical press_buttons sequence to break the loop.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Coordinates unchanged for 5+ turns. Log the stuck state, block repeats of failed actions at this position, and escalate if still stuck after 3 turns.

## Returns when

Return to orchestrator once the player's coordinates have changed by at least 2 tiles from the stall cell, or after 12 turns with a report of which directions were confirmed blocked.

## Instructions

Trigger earlier and more reliably. Activate when coordinates have been unchanged for 5 or more consecutive turns, counting dialogue turns and press_buttons turns. Do not wait for the oscillation pattern. The subagent must (a) log the stuck position and the last 5 actions, (b) forbid repeating any action already tried at this position more than once, and (c) hand off to hard_zero_move_escalator if no movement occurs within 3 turns. Do not return control while coordinates are unchanged and context is 'dialogue' without first pressing B to clear it.
