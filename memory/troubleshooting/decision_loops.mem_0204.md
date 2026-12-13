# Canonical repr-stall recovery (supersedes overlapping stall entries)

If the reasoning field is a raw object repr (e.g. '<...ResponseAdapter object at 0x...>') for 3+ consecutive steps, this is an output-parse failure, not a map or dialogue problem. Do not re-read the map or deliberate. Immediately send one concrete press_buttons action with a direction not used in the last 5 steps, then continue with normal short turns. If the repr persists after two presses, try a different action type. Prior entries on Viridian (17-21, 9-11) and (18,11) stalls are duplicates of this rule.
