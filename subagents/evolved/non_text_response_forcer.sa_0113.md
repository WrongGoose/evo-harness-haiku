# non_text_response_forcer

Detects when the agent's reasoning output is a non-text object repr (e.g. ResponseAdapter object at 0x...) across consecutive steps and forces a concrete, text-described button press to break the loop.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Restore parseable reasoning output and issue a concrete single-button action. If reasoning remains unparsed, escalate to the unchanged-state loop breaker.

## Returns when

Return success when the agent's reasoning is readable text again and the position has changed at least once. Return failure after 10 turns.

## Instructions

Extended trigger: this subagent should also activate when the reasoning field is a non-string object (e.g. a raw ResponseAdapter repr) on 3 or more consecutive steps, not only when the agent emits non-text output. On activation, first issue one plain press_buttons call (A) to clear any pending prompt, then re-request a short plain-text action plan from the main agent in the form 'DIR:<up|down|left|right|A|B>'. Do not accept a plan that repeats the previous direction more than twice. If the same unparsed reasoning persists after two re-requests, hand control to unchanged_state_loop_breaker.
