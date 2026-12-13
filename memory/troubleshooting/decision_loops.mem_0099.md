# Consolidated stall rule (unparsed repr output)

Consolidated repr-stall rule: if output is a ResponseAdapter repr, do NOT reason or re-read the map. Send press_buttons with a direction immediately. Observed failure: ~50 consecutive repr turns at Route22 (8,14) in steps 10551-10600 without a press. Act on the first unparsed turn, not after many.
