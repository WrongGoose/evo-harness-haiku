# Repr stall recurred at Route22 row 15 (steps 9551-9600)

Unparsed ResponseAdapter output persisted ~29 turns at (23,15) before press_buttons LEFT at step 9580 restored movement; it stalled again at (22,15) from step 9582. Rule: on the first unparsed repr turn, call press_buttons with LEFT (westward is the walkable direction on row 15) instead of retrying tool_calls. Do not wait for a third turn. Keep the step count low at 3 HP.
