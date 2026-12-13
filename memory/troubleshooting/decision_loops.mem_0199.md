# Viridian (18,11) stall persisted 50 steps (16151-16200)

At ViridianCity (18,11) every turn from step 16151 to 16200 returned unparsed repr output and no movement. Existing stall rules alone did not break it. If repr output repeats 5 times at the same tile, stop re-reading the map and send one press_buttons with a direction not yet tried at this tile. If that also yields no change, move to a different tile by a different route instead of retrying the same tile.
