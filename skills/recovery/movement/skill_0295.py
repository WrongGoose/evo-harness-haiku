"""stall_direct_press_escape_until_new_tile

Bounded direct-press escape for no-output tool loops. Cycles through directions with press_buttons, checks player_position after each press, and stops once the position leaves the given stall tiles. Designed for the oscillation seen in ViridianCity (21-23,10) where unparsed tool_calls wasted dozens of steps.

effectiveness: high
"""
