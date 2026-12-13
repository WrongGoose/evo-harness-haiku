# Viridian repr stall persisted 45+ steps despite existing rules

Steps 21651-21700: the reasoning field showed a ResponseAdapter repr for about 45 consecutive turns, with no inputs sent. Rule: on any turn whose reasoning is a ResponseAdapter repr, the next output must be press_buttons with one direction (or A). Do not re-issue tool_calls and do not re-deliberate about the map. If the same repr repeats twice, change the direction tried.
