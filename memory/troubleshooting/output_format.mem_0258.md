# Repr output = no action: emit press_buttons directly

When the last response is a ResponseAdapter repr (steps 22351-22400 in ViridianCity), no action executed. Do not deliberate further. Next turn, emit one press_buttons call with a single direction from the verified route (at (17,10): RIGHT to (18,10); at (18,10): LEFT to (17,10) or DOWN per mem_0249). Include a one-line rationale with coordinates. If the repr persists for 2 turns, alternate direction to break the loop.
