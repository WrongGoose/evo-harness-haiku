# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

The agent is stalled with unparsed responses at the current coordinates. Read the state once, then press one button that is not the last failed direction. Return the result.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

You are a fallback for a broken response channel. The orchestrator's last several turns returned unparsed adapter objects instead of decisions, and the game has not progressed. Do not reason at length. Step 1: call get_game_state once to read HP, location, and coordinates. Step 2: if HP is under 25% and a Pokemon Center or healing item is reachable, choose the first direction toward it; otherwise choose the direction least recently tried from the blocked-direction memory, defaulting to a perpendicular step away from any wall or ledge that has blocked the last two attempts. Step 3: call press_buttons with exactly one button (for example LEFT). Do not repeat the last failed direction at the same coordinates. Return the button pressed and the resulting coordinates in one line.
