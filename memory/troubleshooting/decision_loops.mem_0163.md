# Repr stall cadence: one press per unparsed streak

Steps 12751-12800 in Viridian (22,10): ~45 unparsed 'tool_calls' turns, with press_buttons working only when sent. Each press_buttons produced one tile of movement (22->21->20), then the stall resumed. Do not spend turns re-reading the map during a stall. Send press_buttons in the intended direction immediately after any unparsed turn, and keep the step count small between presses.
