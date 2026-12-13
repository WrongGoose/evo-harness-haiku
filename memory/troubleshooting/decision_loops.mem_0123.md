# Row 15 repr stall at (29-30,15): ~30 unparsed turns before press

Steps 9251-9280: about 30 consecutive tool_calls turns at Route22 (30,15) returned unparsed ResponseAdapter output with no movement. Step 9281 press_buttons LEFT moved the agent to (29,15). Steps 9283-9300 then repeated the same unparsed pattern at (29,15). Rule: after 2 unparsed turns on row 15, send press_buttons immediately. Do not wait for more turns.
