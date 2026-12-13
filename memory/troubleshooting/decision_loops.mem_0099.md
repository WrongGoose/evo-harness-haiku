# Consolidated stall rule (unparsed repr output)

AUTHORITATIVE stall rule (unparsed repr output, any location): if the last turn returned a ResponseAdapter repr or unparsed tool_call, call press_buttons on the next turn with the planned direction. Do not count turns and do not re-read the map. Observed failure: steps 9752-9800 at (9,15)/(10,15) went 45+ turns without an action.
