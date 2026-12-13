"""stall_detect_same_tile_then_escape

Detects when the player has remained on the same tile across several consecutive decisions (the state-based loop signal seen at ViridianCity 18,10) and triggers the bounded direction escape. Intended as a guard to call before issuing free-form reasoning actions.

effectiveness: medium
"""
