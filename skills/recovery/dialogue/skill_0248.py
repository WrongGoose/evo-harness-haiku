"""detect_unparsed_reasoning_loop

Guidance rule: if the reasoning field is an unparsed object repr (e.g. 'ResponseAdapter object at'), or the same coordinates repeat for 4 or more consecutive steps, stop issuing the same tool call. Invoke unparsed_reasoning_position_stall_breaker with a bounded attempt count and log the failure instead of repeating the call.

effectiveness: medium
"""
