# Viridian row 17 repr stall: send press_buttons at once

CANONICAL repr-stall rule (applies in all areas): after ONE unparsed tool_calls turn, send press_buttons in the intended direction. Do not wait for multiple unparsed turns. Confirmed at Viridian (18,15-16) steps 12151-12185, where ~35 unparsed turns were wasted before press_buttons worked. Other repr-stall entries are redundant with this rule.
