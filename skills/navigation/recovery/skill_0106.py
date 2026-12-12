"""commit_to_chosen_detour_no_reanalysis

When a route blocked by a one-way ledge row has been identified and a detour chosen (e.g. walk west along a walkable row to a gap, then north), execute the full detour with direction presses, checking position after each batch. Do not re-analyze the map or re-decide between presses. If a press fails to change position, switch to unchanged_position_hard_break_verified_move.

effectiveness: medium
"""
