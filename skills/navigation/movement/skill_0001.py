"""walk_path_verified

Walks a list of single-step directions (UP/DOWN/LEFT/RIGHT), checking the player position after each press. Records which steps moved and which were blocked, and stops after 2 consecutive blocked steps so the caller can re-plan instead of repeating the same press.

effectiveness: medium
"""
