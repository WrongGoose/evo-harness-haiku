# Viridian repr-stall: 50-step tool_calls run (steps 18951-19000)

Evidence: steps 18951-19000 logged ResponseAdapter repr as Reasoning with Action=tool_calls on nearly every turn, while coords stayed within (17,10), (18,10), (18,11). Only press_buttons turns (18958, 18959, 18962, 18984) changed anything. Rule: if the reasoning field is a repr string, do not re-deliberate or re-read the map. Emit one press_buttons immediately, choosing a direction not yet tried from the current tile, with a short coordinate rationale. Repeat until coords change, then resume the Pokecenter objective.
