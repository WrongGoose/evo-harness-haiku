"""ledge_blocked_verified_direction_sweep

When a move is blocked (e.g. by a one-way ledge), try a bounded sequence of directions, verifying player_position after each press. Stops as soon as the position changes or the context leaves overworld (e.g. a battle starts), so it never loops indefinitely.

effectiveness: high
"""
