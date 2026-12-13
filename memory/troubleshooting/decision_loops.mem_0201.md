# Viridian (18,11) stall: switch direction after 10 unparsed turns

At Viridian (18,11), the agent logged 50+ consecutive unparsed tool_calls turns (steps 16351-16400) with no coordinate change. If unparsed output persists for about 10 turns at the same tile, send press_buttons in a direction not yet tried from (18,11) instead of re-reading the map or deliberating. Keep the next action short and concrete.
