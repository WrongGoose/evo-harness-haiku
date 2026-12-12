"""ledge_one_way_check_before_north

Before pressing UP toward a tile marked as a ledge in the map grid, check that the tile is passable from the current side. Ledges can only be jumped down from above, so UP from below is blocked. If the press fails, change direction at once instead of repeating it.

effectiveness: medium
"""
