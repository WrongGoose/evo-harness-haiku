# Route22 west-bound stall at x=35

Goal is the west gate near (8,5) toward Viridian. Agent repeatedly stalls at (35,7)-(35,8), with LEFT blocked and an obstacle near (34,9). Steps 551-600 produced almost no movement. Do not re-parse map rows. Issue one press_buttons with an expected coordinate change, and if coords do not change after 2 attempts, switch to another walkable direction (DOWN, then LEFT, or UP, then LEFT).
