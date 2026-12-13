"""dialogue_at_blocked_tile_then_resume_direction

When a direction press opens dialogue at a tile (e.g., an NPC or sign blocking the path), advance it with A and then re-test the same direction. This avoids returning to the stalled tile and repeating the same blocked press.

effectiveness: medium
"""
