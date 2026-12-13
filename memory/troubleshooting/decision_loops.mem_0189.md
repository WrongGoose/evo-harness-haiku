# Viridian (19-20,10) repr stall, steps 15151-15200

Steps 15151-15164 at (19,10) returned unparsed repr output. Pressing RIGHT at 15165 (press_buttons) moved the agent to (20,10). The repr stall then recurred for about 35 steps at (20,10). Rule: after 3 unparsed turns at this spot, send press_buttons immediately rather than deliberating. Do not repeat UP from (20,10), which the agent judged blocked.
