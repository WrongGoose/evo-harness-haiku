"""npc_blocked_bounded_direction_retry_verified

When an NPC or obstacle blocks the path and the agent is looping without output, cycle through candidate directions one press at a time, verify the position after each press, and stop as soon as the position changes or the attempt budget runs out. Avoids unparsed deliberation loops.

effectiveness: medium
"""
