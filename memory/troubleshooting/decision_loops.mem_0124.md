# Route22 (27,15) repr stall, steps 9351-9400

Agent sat at Route22 (27,15) for ~50 turns with unparsed ResponseAdapter reasoning and no movement. Fix: on the 2nd consecutive unparsed turn at any Route22 coordinate, call press_buttons with a direction toward the intended exit (LEFT/westward along row 15) instead of waiting. Do not re-read the map while this pattern is active.
