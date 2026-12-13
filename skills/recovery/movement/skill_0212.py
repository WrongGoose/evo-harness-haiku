"""bounded_position_verified_unstick

Bounded direction sweep for no-output or stalled states. Tries each direction up to 2 times, checks player_position after every press, and stops on the first change. Caps total presses so it cannot loop indefinitely. Args: moves (list of directions, optional), max_tries (int, optional).

effectiveness: high
"""
