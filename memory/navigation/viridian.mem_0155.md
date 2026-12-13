# Viridian x=18 north column stall (steps 11951-12000)

Walking north up the open column x=18 from y=26 to y=23 produced ~45 consecutive unparsed tool_calls at (18,23). Each press_buttons UP moved the agent only 1-2 tiles before stalling again. On repr output at this column, send press_buttons immediately rather than re-parsing; if still stuck after 2 presses, try LEFT or RIGHT to step off the column.
