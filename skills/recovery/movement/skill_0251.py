"""unparsed_loop_code_direct_press_until_progress

Code-driven breaker for loops where model reasoning is unparsed and only tool_calls are returned with no movement. Presses directions in a fixed rotation, verifies position after every press, and stops once the position changes. Bounded to avoid infinite loops. Does not depend on model reasoning.

effectiveness: medium
"""
