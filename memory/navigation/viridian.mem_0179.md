# Viridian (20-21,10) oscillation, steps 14151-14200

Steps 14151-14200: the agent alternated between (21,10) and (20,10) for about 50 steps. Most turns returned unparsed ResponseAdapter output. Only the explicit press_buttons calls moved it: LEFT from (21,10) to (20,10), RIGHT from (20,10) to (21,10). UP from (20,10) reported no movement (blocked). Do not spend turns re-reading the map here. Use one press_buttons per unparsed streak, then try a different untested direction (e.g. DOWN or a different column) rather than repeating UP.
