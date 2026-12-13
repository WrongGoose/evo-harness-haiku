# Repr stall at Route22 (35-36,15): press_buttons is the working fix

Steps 8751-8800: tool_calls returned ResponseAdapter repr for about 50 turns at (35,15) and (36,15). Resending the reasoning as a plain string did not fix it (steps 8755, 8760). The only move that executed was press_buttons RIGHT at step 8791, which advanced the player from (35,15) to (36,15). After 3 unparsed turns, send press_buttons immediately and do not retry the tool_calls format.
