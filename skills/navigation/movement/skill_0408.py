"""viridian_blocked_npc_detour_to_route2

Viridian City workaround: when the north path at (18,9) is blocked by an NPC or 'private property' fence, do not retry talking to the NPC. Instead, move west to column 16 or 17 with verified single steps, confirm the tiles above with get_map_data, and route north through the open column. Abandon the attempt after a bounded number of tries and try a different column.

effectiveness: low
"""
