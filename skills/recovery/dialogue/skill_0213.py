"""low_hp_heal_before_route_progress

When HP is critically low (e.g., under 25%) during a route traversal, stop forward progress and retreat to the nearest Pokemon Center before continuing. Avoids repeated attempts to advance while at 3/24 HP, which the agent did on Route22.

effectiveness: high
"""
