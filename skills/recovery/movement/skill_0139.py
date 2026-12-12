"""critical_hp_heal_before_progress

When the lead Pokemon is below roughly 25% HP, stop exploring and head to the nearest Pokemon Center to heal before continuing. Do not keep walking toward gates or distant targets at 3/24 HP. Check the game state first, then route with map data toward the Center's warp, using verified walks. Avoid idle tool calls with no output, which caused the Route22 loop.

effectiveness: medium
"""
