# Viridian (21,11) unparsed stall: issue one direction input

At ViridianCity (21,11), steps 19751-19800 produced only unparsed tool_calls output (no moves). Do not plan a longer route at this tile. Send one press_buttons with a single direction (UP first, toward the north exit at x=17-19), then check whether coords changed. If coords are unchanged after 2 attempts, switch to LEFT. Follow the canonical rule in mem_0204.
