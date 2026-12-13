"""blocked_route_detour_after_private_property_sign

When a movement into a tile is blocked by a sign or NPC message (for example 'private property' in Viridian City), do not retry the same column. Record the blocked tile, then take one lateral step away from it and re-check position before choosing a new route. Limits the number of retries to avoid repeated dialogue loops.

effectiveness: medium
"""
