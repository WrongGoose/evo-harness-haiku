# Hard rule: 3 unparsed turns -> press_buttons immediately

Hard rule: 3 unparsed tool_calls turns in a row -> issue press_buttons immediately on the next turn. Repeated loops at (4,14), (4,6), (11,9), (3,10) show this rule is not being followed. Do not wait for a parsed response before moving.
