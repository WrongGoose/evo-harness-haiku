"""same_coord_stall_bounded_escape_verified

same_coord_stall_bounded_escape_verified. Did not prevent a ~47-step stall at ViridianCity (19,10). The agent kept re-deliberating instead of committing to a verified press. Prefer skill_0032-style bounded sweeps that verify position after each press, or the new same_coord_loop_commit_direction_verified skill.

effectiveness: low
"""
