# Viridian west edge repr stall at 3/24 HP (steps 11251-11298)

In Viridian City, repr output stalled the agent at (0,14) for about 18 turns and at (0,16) for about 28 turns. Only press_buttons broke it (step 11269 south, step 11294 planned east along row 17). Apply the one-unparsed-turn rule immediately: send press_buttons instead of waiting for tool_calls to parse.
