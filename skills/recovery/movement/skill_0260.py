"""bounded_building_exit_then_north_verified

Escapes a building door or stuck tile by pressing a committed direction (default DOWN to leave the house, then UP/north) up to a fixed number of attempts. It verifies position after each press and exits as soon as coordinates or location change, so it cannot loop indefinitely on unparsed reasoning.

effectiveness: medium
"""
