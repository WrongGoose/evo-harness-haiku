# non_text_response_forcer

Detects when the agent's reasoning output is a non-text object repr (e.g. ResponseAdapter object at 0x...) across consecutive steps and forces a concrete, text-described button press to break the loop.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Force a valid, executed button press on every turn. Recover from unreadable responses by immediately pressing a direction or B.

## Returns when

Return success when the agent's reasoning is readable text again and the position has changed at least once. Return failure after 10 turns.

## Instructions

Use this when the main agent's turns return unrendered response objects or produce no executed action. Every turn must end with exactly one concrete press_buttons call. If the previous turn's reasoning is an unreadable object, do not repeat it; immediately issue a press_buttons call for the next intended direction, or B if no direction is clear. Keep reasoning to one short sentence that names the button being pressed and the expected result. If three turns in a row end without a press_buttons call, invoke tool_call_noop_breaker.
