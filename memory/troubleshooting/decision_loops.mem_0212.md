# Viridian (18,11) repr stall, steps 17751-17800

Fifty consecutive turns at (18,11) returned unparsed ResponseAdapter output. The one readable turn (17773) planned press_buttons UP toward (18,10), but the stall continued after it, so a single plain-sentence reasoning turn does not clear the loop. Recovery should change the action type, not just the wording: try a different direction, a B or A press, or a menu open/close, then verify coordinates before planning again.
