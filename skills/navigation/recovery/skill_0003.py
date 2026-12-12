"""stuck_detector_check

stuck_detector_check: Did not break the roughly 45-step loop in Oak's Lab. The agent saw 'possible loop' warnings for over 40 steps and kept repeating the same actions. The detector needs to trigger a hard fallback, such as leaving the room, trying a different NPC or exit, or calling a replan, rather than only flagging the pattern.

effectiveness: low
"""
