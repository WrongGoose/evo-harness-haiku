# Route22 (6,14) dead end: ledge north blocks Viridian approach

At (6,14) on Route22 the tile north (6,13) is a down-only ledge, so UP does nothing. Do not retry UP here. Use a verified path instead: row 12 west to Viridian (mem_0043), or the x=4 south column (mem_0058), or x=11 north to Viridian Center (mem_0054). If tool_calls output is unparsed, emit press_buttons immediately with an explicit sequence such as [LEFT, LEFT, UP] rather than deliberating.
