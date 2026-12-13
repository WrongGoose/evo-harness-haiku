"""heal_at_pokecenter_when_critical_hp

When HP is critically low (roughly under 25% of max) and no battle is active, stop exploring and head to the nearest Pokemon Center before any further route progress. Do not spend many steps on a blocked tile while at low HP; switch to a reachable retreat path instead.

effectiveness: high
"""
