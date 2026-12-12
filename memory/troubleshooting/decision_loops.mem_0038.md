# Unparsed tool calls at Route22 (16,8), steps 1851-1900

Steps 1851-1867 and 1870-1900 returned unparsed tool-call objects (ResponseAdapter) with no movement, at (15,12) and (16,8). Direct press_buttons calls succeeded when used (e.g., RIGHT to (16,12), UP x4 to (16,8) at steps 1866-1883). If a turn returns an unparsed tool call, issue a plain press_buttons with one direction instead of re-deliberating. Expect the coordinate to change by one tile; if it does not, try a different direction.
