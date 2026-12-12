"""stall_loop_hard_limit

stall_loop_hard_limit should have fired after about 5-8 repeated same-tile steps. In the trace, roughly 45 steps passed at the same coordinates with no real input, so the limit should trigger a concrete detour action rather than more reasoning.

effectiveness: medium
"""
