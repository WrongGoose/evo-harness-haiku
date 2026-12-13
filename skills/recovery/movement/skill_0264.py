"""unparsed_loop_bounded_direct_press_escape

Breaks an unparsed-response tool_calls loop by directly pressing directions (preferred direction first, then the others) and verifying position after each press. Stops as soon as the position changes. Bounded to a fixed number of attempts so it cannot loop indefinitely.

effectiveness: high
"""
