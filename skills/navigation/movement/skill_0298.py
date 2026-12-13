"""ledge_blocked_lateral_detour

When a northward route is blocked by a one-way ledge or wall at the current tile, tries a lateral step (LEFT or RIGHT) and then re-attempts UP, verifying position each time. Avoids repeatedly pressing into the same blocked tile.

effectiveness: medium
"""
