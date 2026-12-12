# Row 14 eastward run to x=26 (steps 5151-5200)

Row 14 east from x=15 to x=26 verified with press_buttons RIGHT (one step per press, no blocks). Unparsed tool_calls stalls occur at x=15, 17, 18, 22, 25 and 26. At (26,14), 10+ unparsed turns in a row. Recovery: send press_buttons RIGHT immediately after 2 unparsed turns, rather than waiting for a parse.
