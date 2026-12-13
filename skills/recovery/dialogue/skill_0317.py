"""unparsed_response_object_direct_press_fallback

If the reasoning field contains an unparsed object repr (e.g., 'ResponseAdapter object at 0x...') for several consecutive steps, immediately switch to direct button presses with explicit reasoning text and check position after each press. This detects garbled output loops that the existing unparsed-loop detector missed over ~85 steps.

effectiveness: medium
"""
