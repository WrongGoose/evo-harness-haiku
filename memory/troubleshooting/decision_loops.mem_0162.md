# Repr stall persisted ~45 turns (steps 12651-12700)

Across steps 12651-12700 the agent sent tool_calls that returned unparsed ResponseAdapter output for ~45 consecutive turns, in the nickname house (2,7) and then at Viridian (21-22,10). The existing 'press after 1-3 unparsed turns' rules were not followed. Hard rule: after 2 consecutive unparsed/repr outputs, the next action must be press_buttons, regardless of plan. Do not re-read the map or deliberate while stalled.
