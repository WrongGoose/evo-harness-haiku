# Viridian blocker layout and action rule (consolidated)

Known blockers on the north route: sleeping old man at (18,9) blocks UP from (18,10); girl NPC at (17,9) blocks UP from (17,10). Stepping onto (19,9) from (19,10) triggers the 'private property' dialogue, so it is not a passage. Untested or pending: x=20 north (see mem_0158). Pattern seen at steps 20851-20900: sitting at (17,10)/(18,10) and re-deliberating produced no progress. Rule: when stuck, send one press_buttons with a direction (RIGHT then UP is the next untried sequence) and re-read coordinates only after the move result.
