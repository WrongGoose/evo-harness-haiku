# Viridian (20-21,10) repr stall, steps 13951-14000

Steps 13951-14000: about 50 consecutive unparsed repr turns at (21,10), then (20,10). Only one press_buttons (LEFT, step 13977) was sent, and the unparsed streak continued for about 22 turns after it. Waiting for a parse does not recover. On the first unparsed turn, send press_buttons immediately. If the coords stay the same after 2 presses, switch direction (e.g., UP or DOWN) rather than repeating the same press or re-reading the map.
