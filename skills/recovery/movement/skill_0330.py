"""unparsed_loop_bounded_escape_position_verified

Breaks a stalled same-tile loop caused by unparsed or missing reasoning. Clears any dialogue with B, then tries each direction in order with a bounded attempt count, checking player_position after every press. Returns as soon as the position changes, otherwise reports failure so a higher-level recovery can take over.

effectiveness: medium
"""
