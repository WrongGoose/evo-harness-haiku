# Route22 (35,10-11) hard stall, steps 751-800

Agent remained at (35,10) or (35,11) for ~50 steps. LEFT was blocked at both tiles. Most steps logged no usable reasoning (parse failure), so the loop ran without active decisions. When the movement preview shows the goal direction blocked, do not re-deliberate on the same tile. Take one perpendicular step (UP or DOWN), confirm the coordinate changed, then re-plan from the new tile. If coordinates do not change after one press, stop and try a different direction rather than repeating the same press.
