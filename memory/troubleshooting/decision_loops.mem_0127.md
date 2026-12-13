# Row 15 repr stall: act on the first repeat, not after a count

Steps 9651-9700: about 45 turns at Route22 x=16-19, y=15 were unparsed repr output (tool_calls with no move), with press_buttons only every ~5th turn. Counting to 2 or 3 unparsed turns before acting has not worked here. Rule: if the reasoning field is a ResponseAdapter repr, send press_buttons LEFT immediately on the next turn (westward along row 15 toward the Viridian gate), then re-check position. Do not re-read the map at low HP.
