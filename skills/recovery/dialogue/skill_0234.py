"""low_hp_heal_before_any_route_action

If HP is below about 25% (for example 3/24 on Route22), stop all route progress. Walk toward the nearest Pokemon Center, or use the known heal path, and heal before any further movement or battle. Do not repeat tool calls without output. Use one press per step and check state after each press.

effectiveness: high
"""
