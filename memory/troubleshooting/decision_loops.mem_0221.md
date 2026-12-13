# Viridian (17,10) blocker unstick: act, don't re-deliberate

At Viridian (17,10) the girl at (17,9) and the sleeping old man at (18,9) block north. If tool_calls output is unparsed for 3 or more consecutive turns, issue a press_buttons action immediately in a direction that is not blocked (LEFT or DOWN), then re-read the coordinates. Do not reason about the NPC positions again before acting. Keep the rationale to one line with coordinates.
