"""low_hp_heal_first_then_route

When HP is critical (under 25%), stop route planning and head to the nearest Pokemon Center first. Check HP and location each step. If the position is unchanged after a press, fall back to the direct sweep skill. Do not explore ledges or gates before healing.

effectiveness: medium
"""
