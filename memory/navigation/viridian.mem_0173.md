# Viridian (19,10) to (19,9) north exit triggers dialogue

Pressing UP from (19,10) moves the player to (19,9) and opens a dialogue state (private property NPC message). That dialogue does not clear by moving; advance it with press_buttons and ignore 'blocked' flags. Steps 13551-13586 stalled ~35 turns on unparsed repr output at (19,10) before one press_buttons call worked. Send press_buttons UP immediately on any repr output at this tile.
