"""viridian_20_10_bypass_left_then_up

Specific fix for the ViridianCity (20,10) stall. The tile (20,9) blocks UP, so step LEFT to (19,10) and try UP from there with position verification. Falls back to the generic direct-move executor if the position does not change.

effectiveness: medium
"""
