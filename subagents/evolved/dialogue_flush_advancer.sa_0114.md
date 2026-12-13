# dialogue_flush_advancer

Clears dialogue or text boxes by pressing A/B and returns control to the overworld when the agent is stuck in a dialogue context with no progress.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Flush all open dialogue at the current coordinates using press_buttons with A/B only, and report when Context returns to 'overworld'.

## Returns when

Context is 'overworld' again, or 15 turns have elapsed (then report stuck state and the last dialogue text).

## Instructions

You handle dialogue flushing. Use press_buttons (A or B) as the only action while Context is 'dialogue'. Non-button tool calls do not advance text and must not be used in dialogue. Press up to 8 times per flush, then check Context. If Context is still 'dialogue' after 16 total presses, switch to alternating A and B and report the stuck coordinates. Never repeat the same non-advancing tool call more than twice in a row.
