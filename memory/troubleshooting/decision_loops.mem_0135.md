# Row 14 west-end repr loop at 3/24 HP (steps 10451-10500)

Observed: ~15 consecutive repr-output turns at (3,14) and (2,14) with only one press_buttons per cycle. Rule: if reasoning is a ResponseAdapter repr, immediately issue press_buttons with the planned direction (LEFT toward x=4 then SOUTH to Viridian per mem_0058/mem_0061) instead of re-reading the map. Do not wait more than 2 unparsed turns at low HP.
