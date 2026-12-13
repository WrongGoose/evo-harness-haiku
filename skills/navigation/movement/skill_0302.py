"""avoid_reentering_dialog_trigger_tile

After exiting a dialogue at a tile, do not immediately step back toward the tile that re-triggered it (e.g., pressing UP from (19,10) returned to (19,9) into dialogue). Record the trigger coordinate and choose a different direction or path for the next move, verifying the position changed and context is 'overworld'.

effectiveness: medium
"""
