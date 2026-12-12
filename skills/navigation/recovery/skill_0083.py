"""low_hp_route_walk_verified_press

Walks in a fixed direction list using press_buttons only, checking position after each press. Stops when a press fails to move the player or the step budget is reached. Use when reasoning is garbled or the agent is looping on tool_calls with no effect (e.g. Route22 north toward Viridian Pokemon Center at low HP).

effectiveness: high
"""
