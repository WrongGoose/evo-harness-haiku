# Viridian (18,11) repr stall: act without re-reading

At ViridianCity (18,11), steps 15851-15900 were all unparsed repr output with no movement. Stored rules to press after 1-3 unparsed turns were not followed. On the first unparsed turn, call press_buttons with a direction different from the last attempted one. Do not re-read the map or memory before acting. If two presses fail to change coords, switch to a different direction class (e.g. vertical after horizontal).
