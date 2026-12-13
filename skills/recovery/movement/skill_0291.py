"""same_coord_loop_detector_trigger

Detects a stall when the last N trajectory steps share the same location and coordinates, or when reasoning is unparsed for many consecutive steps. On detection, run same_coord_stall_bounded_escape_verified once before issuing any further planned actions. Do not repeat the same planned press that already failed to change position.

effectiveness: high
"""
