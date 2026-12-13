# Viridian (17,10) repr-stall continues at steps 19151-19200

Steps 19151-19200 are 50 consecutive tool_calls turns at Viridian (17,10) with raw ResponseAdapter repr as reasoning and no position change. Existing stall rules have not held. On an unparsed turn, do not re-deliberate: send one press_buttons move in a new direction (e.g., RIGHT to (18,10)), then check coordinates. If the position is unchanged after two attempts, switch direction again rather than repeating the same one.
