# Unparsed turns cause ~40-step idle stall (Route22 12,12)

Steps 1551-1600 at Route22 (11-12,12): most turns returned tool calls with no press_buttons, so the character did not move for about 40 steps. Only steps 1556 and 1595 issued presses. When a turn produces no action, the next turn must call press_buttons immediately with the best open direction. Do not re-read the map or re-plan before pressing. If UP is blocked, try LEFT or RIGHT on the next turn.
