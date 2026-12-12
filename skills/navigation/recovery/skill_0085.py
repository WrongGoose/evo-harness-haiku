"""gate_exit_scripted_walk_verified

Scripted, bounded walk for leaving a gate or building warp when the model's responses are unreliable. Clears any open dialogue with B, presses one direction per step, verifies the location after each press, and stops as soon as the map changes or the step budget runs out. Pass args.directions as a list such as ['UP','UP','UP'].

effectiveness: high
"""
