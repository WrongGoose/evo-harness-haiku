# Route22 row 15 unparsed stall (steps 5951-5972)

On Route22 row 15 near x=27-29, roughly 15 consecutive tool_calls turns produced no movement (unparsed ResponseAdapter output). A single press_buttons LEFT moved the player one tile each time. Rule: after 3 unparsed turns, send press_buttons in the intended direction immediately instead of re-parsing.
