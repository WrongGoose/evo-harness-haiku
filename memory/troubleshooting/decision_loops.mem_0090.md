# East-end Route22 stall signature (steps 6251-6300)

Repeated tool_calls turns that return ResponseAdapter repr with no coordinate change at the same tile (e.g., 15+ turns at (33,14), 15+ at (37,14)) are a stall, not progress. Issue press_buttons with a direction after 3 such turns. Successful press_buttons moves (e.g., RIGHT from 33->34->35->36->37) reset the stall.
