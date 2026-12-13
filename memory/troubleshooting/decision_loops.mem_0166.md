# Viridian (17-18,10) repr stall, steps 12952-13000

About 48 consecutive tool_calls returned unparsed ResponseAdapter output at (17,10)/(18,10) with no movement. Fix: after 2 unparsed tool_calls in a row, send one press_buttons immediately (e.g., LEFT or UP toward the open edge). Do not write long map analysis during the stall. Break the loop by changing direction, not by re-reading the map.
