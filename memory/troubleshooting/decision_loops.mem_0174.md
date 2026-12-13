# Viridian (19,10) 70-step unparsed loop: act on the first unparsed turn

Steps 13651-13700 at Viridian (19,10) produced only repr output and no movement. Do not wait for a clean parse. After any unparsed tool_calls turn, immediately send press_buttons with a direction that differs from the last attempt (e.g., LEFT or RIGHT away from the blocked north cell (19,9)). If two consecutive unparsed turns occur at the same tile, send press_buttons on the next turn regardless of the parse. Do not re-read the map or deliberate about the north exit.
