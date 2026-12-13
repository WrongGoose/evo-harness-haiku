# Stall recurs after every successful move

At Viridian (20-21,10), a successful press_buttons move does not end the repr stall. Unparsed tool_calls resumed within 1 turn after each move (steps 14088-14100). After any move, the next turn should be press_buttons again, not tool_calls or map analysis. Do not re-derive the north-exit route from the map while stalled; each attempt has produced ~35 wasted steps.
