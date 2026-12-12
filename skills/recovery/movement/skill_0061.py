"""ledge_blocked_sidestep_then_north

When UP is blocked by a one-way ledge (position unchanged after pressing UP), alternate a sidestep (LEFT or RIGHT) with an UP press, verifying coordinates after each attempt. Stops as soon as the player moves north of the starting row, or after max_tries attempts. Args: side ('LEFT' or 'RIGHT'), max_tries (int).

effectiveness: medium
"""
