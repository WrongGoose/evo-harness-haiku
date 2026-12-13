# East probe along row 10 (steps 14451-14500)

From (21,10), press_buttons RIGHT moved the agent to (22,10) and then to (23,10). Moving LEFT from (23,10) returned to (22,10). (22,9) is impassable, so do not retry UP from (22,10). Each step showed 10-15 unparsed tool_calls turns before the next press. Next test: from (23,10), try RIGHT or DOWN once to find whether the row continues east, rather than oscillating between (22,10) and (23,10).
