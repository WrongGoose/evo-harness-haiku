# Route22 row-12 stall at (10,12), steps 1467-1500

Stall recurred at (8,12) steps 1451-1461 and (10,12) steps 1467-1500. Moves RIGHT from (8,12) to (9,12) and (9,12) to (10,12) worked via press_buttons, then output stopped. Rule: after 2 consecutive turns with no press, issue press_buttons immediately (one direction, no re-parsing map rows). Do not re-check row 9 gap at x=11 until the agent is actually moving. Goal remains gate at (8,5).
