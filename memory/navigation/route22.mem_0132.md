# Route22 (37,15) to (37,14): UP via press_buttons worked

At Route22 (37,15), after roughly 60 unparsed tool_calls turns (steps 10151-10182), a single press_buttons UP moved the player to (37,14) at step 10183. Use press_buttons immediately after 2 unparsed turns at this column rather than waiting. Once at (37,14), the next moves should be west toward the Viridian heal route, not re-parsing the map.
