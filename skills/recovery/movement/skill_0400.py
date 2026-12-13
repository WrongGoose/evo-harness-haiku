"""same_tile_stall_detect_then_break_or_route_around

Guideline: if the same coords repeat for 3 or more consecutive overworld steps, stop re-planning the same route. Run overworld_stall_bounded_dir_sweep_pos_check once, then choose a different route or a different target (for example, a path via an alternate row or a warp) rather than re-reasoning about the blocked tile. Avoid emitting tool_calls with no press.

effectiveness: medium
"""
