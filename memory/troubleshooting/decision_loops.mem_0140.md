# Repr stall: press_buttons immediately after one unparsed turn

Observed steps 10951-11000 on Route22 row 15: almost every tool_calls turn returned a ResponseAdapter repr with no move executed. Each press_buttons call advanced the player one tile east. Rule: after at most one unparsed tool_calls turn, issue press_buttons with a single direction. Do not re-plan the route while stalled.
