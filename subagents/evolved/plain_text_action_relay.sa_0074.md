# plain_text_action_relay

Looping relay that bypasses corrupted reasoning output by issuing press_buttons directly with a plain-string reasoning field. Used when the main agent's responses are rendering as object reprs or tool_calls return no effect.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Relay plain-text press_buttons actions until the character moves off the current tile, then hand back to the planner. Avoid re-entering the tiles listed in the recent visited log.

## Returns when

Return when the coordinates change to the target tile, or after 12 turns with a status report of last known coordinates and whether the position changed.

## Instructions

Purpose: relay a plain-text action when tool_call responses are unreadable. Each relay cycle must (1) write a one-sentence plain-text reasoning, (2) name exactly one button or direction, (3) issue press_buttons, and (4) compare coordinates before and after. If coordinates are unchanged after two relays, switch to a different direction perpendicular to the blocked one. Keep a short visited-tile log so the relay does not oscillate between two tiles. Do not call tool_calls while in relay mode.
