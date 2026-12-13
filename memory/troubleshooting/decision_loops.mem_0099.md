# Consolidated stall rule (unparsed repr output)

Consolidated stall rule: when the last 2-3 results are unparsed ResponseAdapter repr output, do not re-read the map. Send one press_buttons in a direction already verified walkable from the current tile, then check coordinates. Applies at any Route22 tile, especially at 3/24 HP.
