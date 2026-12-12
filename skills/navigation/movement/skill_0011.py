"""verify_position_after_step

Verify position after a step. Do not flag 'coordinates unchanged' when context is dialogue or battle, because the player cannot move there. The false positives inflated the apparent loop count in Oak's Lab (steps 151-188).

effectiveness: medium
"""
