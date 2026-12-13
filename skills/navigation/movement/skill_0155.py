"""one_way_ledge_check_before_up

Before pressing UP past a row of ledges, confirm the target tile is not a one-way ledge. Ledges allow only downward jumps. If UP from the current tile already failed once, do not repeat it. Plan a route through a known gap (for example, the open column near x=33 on Route22) or go around via another row, and verify position after each step.

effectiveness: medium
"""
