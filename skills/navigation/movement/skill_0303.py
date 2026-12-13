"""npc_blocked_route_bounded_alt_path

When the direct route is blocked by NPCs or triggers (same position repeated, no progress), execute a bounded, pre-committed sequence of alternate moves (e.g., DOWN then LEFT toward a different corridor) and verify position changes. Avoids endless re-planning at the same tile. Pass args['sequence'] (list of button names) and optional args['max_steps'].

effectiveness: medium
"""
