"""low_hp_no_known_center_stop_and_plan

When HP is critically low (about 3/24) and the nearest Pokemon Center is unknown, stop re-reading the map. Commit to one bounded direct-walk segment toward the best-known heal target (Viridian for this route), then verify position. Do not loop on reasoning about geography while no action is being taken.

effectiveness: medium
"""
