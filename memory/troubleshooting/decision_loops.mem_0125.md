# Repr stall lasted ~30 turns at low HP (steps 9451-9480)

At Route22 (26,15) the agent produced unparsed repr output for about 30 consecutive turns while at 3/24 HP. The loop only broke when it wrote an explicit action (press_buttons LEFT). Do not wait for a repr turn to clear. On the first unparsed turn at low HP, send press_buttons with a concrete direction, then re-check position. Positional 'same location' warnings alone are not a reason to stall.
