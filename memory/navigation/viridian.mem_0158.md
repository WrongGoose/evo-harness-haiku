# Viridian (19,9) dialogue and x=20 north test

At (19,9) the north exit is occupied by NPC dialogue; advance it with press_buttons, not repeated tool_calls. After dialogue, (19,10) is reachable and stepping RIGHT to (20,10) is the untested route north via x=20. If tool_calls return unparsed output at (20,10) more than once, send one press_buttons immediately and then retry a single move. Do not repeat tool_calls at the same tile.
