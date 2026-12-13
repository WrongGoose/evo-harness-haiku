# Viridian (23,26) post-heal repr stall: press immediately

After the Viridian Pokecenter nurse heal (Party 24/24), the agent stalled at (23,26) for ~50 steps (11851-11900) emitting only unparsed tool_calls repr output. Do not re-read the map or re-plan. After one unparsed turn, send press_buttons with a direction (LEFT toward x=18 to start the Pewter route), then check position. Repeat until coords change.
