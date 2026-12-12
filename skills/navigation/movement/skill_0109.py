"""verified_east_march_row

Walks east one tile per RIGHT press along a fixed row until target x is reached. Verifies position after each press and stops after 3 consecutive non-moves so the caller can fall back to recovery skills. Avoids idle no-press steps.

effectiveness: high
"""
