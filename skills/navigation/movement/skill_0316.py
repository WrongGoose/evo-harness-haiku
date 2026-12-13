"""stuck_same_tile_escalate_to_alternate_route

Policy for repeated same-tile stalls (3+ consecutive steps at the same coordinates with no movement). Do not repeat the same press. Step 1: clear dialogue with B. Step 2: run a bounded direction rotation. Step 3: if still blocked, pick a different column or path by scanning the map grid for an alternate walkable route, or wait several turns for NPCs to move before retrying. Never send the same movement more than twice in a row.

effectiveness: medium
"""
