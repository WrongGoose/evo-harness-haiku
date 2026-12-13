# Repr stall: press_buttons immediately after one unparsed turn

Repr stall rule, strengthened: after ONE unparsed tool_calls turn, send press_buttons in a new direction immediately. Steps 11051-11069 at (33,12) and 11075-11099 at (35,12) show roughly 30 unparsed turns when the agent waited. Waiting does not recover; a press does.
