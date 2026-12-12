"""stuck_detector_check

Checks whether the player has moved over the last N position snapshots. If not, it returns stuck=True so the agent changes strategy, such as walking around an NPC, advancing dialogue, or trying a different exit, rather than repeating the same press. Lesson from the Oak's Lab loop, where about 20 steps were spent at (5,3) with no movement.

effectiveness: medium
"""
