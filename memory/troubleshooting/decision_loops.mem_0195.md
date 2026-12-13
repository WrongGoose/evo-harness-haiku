# Repr stall persists past one press: escalate action type

If unparsed repr output continues for more than ~20 steps after a single press_buttons, a single press is not enough. Stop re-reading the map. Send a different action type: press B to clear any hidden menu or dialogue, then a direction away from the stuck tile (not the one that failed). Then send a concrete move and confirm the coordinate changed. Observed: (18,11) stall from steps 15751-15800 with no progress.
