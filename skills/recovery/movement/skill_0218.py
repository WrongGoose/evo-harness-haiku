"""bounded_position_verified_stall_breaker

Escapes a stall without relying on model reasoning. Cycles through directions, pressing one at a time, and checks get_game_state after each press. It stops as soon as player_position changes, or after a bounded number of tries, and returns the attempted directions so the caller can escalate, for example to a menu or B press.

effectiveness: medium
"""
