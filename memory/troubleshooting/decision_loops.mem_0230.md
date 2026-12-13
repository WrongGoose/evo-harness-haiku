# Viridian (20,10)-(20,11)-(19,11) oscillation, steps 19651-19700

Unparsed tool_calls dominated ~40 steps. The agent blocked north at (20,10), pressed DOWN to (20,11), then LEFT to (19,11), then planned RIGHT back toward x=24 along row 11. That is a 2-tile back-and-forth, not progress. Rule: after a blocked north at (20,10), commit to one heading (e.g., east along row 11 to x=24) and send 3+ consecutive press_buttons in that direction without re-planning at each tile. Do not return to (20,11) from (19,11) without a new reason.
