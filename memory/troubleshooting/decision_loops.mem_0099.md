# Consolidated stall rule (unparsed repr output)

Consolidated stall rule (unparsed repr output): if tool_calls return ResponseAdapter repr for 3+ consecutive turns, send one press_buttons in the current travel direction. Row 14 eastbound (steps 10051-10100): stalls lasted up to ~24 turns at (29,14); each press_buttons RIGHT advanced one tile. Do not re-read the map during a stall.
