"""route22_oscillation_breaker_verified

Breaks a back-and-forth oscillation by trying directions in a given preference order (default: UP, RIGHT, DOWN, LEFT) and stopping at the first one that changes player_position. Bounded to a small number of presses so it cannot loop indefinitely. Returns whether movement occurred, the start and end positions, and the attempts made.

effectiveness: medium
"""
