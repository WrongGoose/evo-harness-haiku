"""unparsed_response_tool_loop_detector

Detects the failure signature seen in steps 11951-12000: reasoning fields containing 'ResponseAdapter object at' and action 'tool_calls' with no state change for 3+ consecutive steps. On detection, stop issuing tool_calls and invoke bounded_direct_press_break_tool_loop_verified. Prefer press_buttons directly over any further model-generated plans.

effectiveness: high
"""
