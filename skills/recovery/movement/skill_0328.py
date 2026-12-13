"""same_tile_stall_detect_then_escape

Detection rule: if the player's coordinates are unchanged for about 10 or more consecutive steps while the context is overworld, treat it as a stall. Run unparsed_stall_bounded_escape_position_verified once, then resume normal navigation. If the stall persists after the escape, switch to a different route or target rather than repeating the same action.

effectiveness: medium
"""
