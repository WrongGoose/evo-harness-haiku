# Hard rule: 3 unparsed turns -> press_buttons immediately

Hard rule, no exceptions: after 3 consecutive unparsed tool_calls turns, the next action MUST be press_buttons. Steps 5551-5566 show ~16 unparsed turns in a row at (37,14) before any press_buttons, so the rule was violated.
