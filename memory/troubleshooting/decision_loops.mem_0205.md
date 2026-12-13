# Repr stall: single escalation order at Viridian (18,11)

If output is an unparsed ResponseAdapter repr at (18,11) for more than 5 turns, do not re-read the map or re-plan. Send one press_buttons with a different direction than the last successful move, then alternate between two directions and A. Steps 16851-16900 showed the stall persisted through the rules already stored, so the trigger should be the 5th unparsed turn, not the 10th. Use this entry instead of the overlapping stall entries.
