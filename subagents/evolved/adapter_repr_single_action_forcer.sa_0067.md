# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Break the repr-leak loop: read game state, then press one direction at a time, and rotate directions when a press does not move the character.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Trigger: the previous turn's reasoning was a raw object repr (e.g. 'ResponseAdapter object at 0x...'), or the agent has issued 3 or more consecutive tool_calls turns with an unparsed or empty reasoning field. Behavior: do not call tool_calls again without a fresh read. First call get_game_state to read HP, coordinates, and the map. Then issue exactly one press_buttons call with a single direction chosen from the current state, not a long list. After each press, check whether coordinates changed. If they did not, mark that direction as blocked for the current tile and choose a different direction on the next press. Never issue more than 2 consecutive turns without a coordinate change or a new state read. Return to the orchestrator once the repr leak has cleared and a reasoning sentence is produced again, or after 8 turns.
