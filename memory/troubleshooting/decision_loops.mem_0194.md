# Viridian (18,11) repr stall, steps 15651-15700

Steps 15651-15700 at ViridianCity (18,11): 50 consecutive turns returned unparsed ResponseAdapter repr output with no move or press. The stall moves with the agent across Viridian tiles (see mem_0193 at 18,10), so it is a parsing failure, not a map problem. Do not re-read the map or deliberate. On the first unparsed turn, send one press_buttons call (per mem_0174 and mem_0147) and resume normal moves. If the streak passes 5 turns, send press_buttons again.
