# Viridian (17-18,10) 50-step RIGHT/LEFT oscillation, steps 15451-15500

Observed pattern: alternating RIGHT from (17,10) and LEFT from (18,10) with ~30 unparsed tool_calls between them. No north progress. Rule: if the agent is at (17,10) or (18,10) and the last 3 turns show no new coordinates, stop checking the map and send one press_buttons in a single direction. Do not re-evaluate the north exit until the position changes. Prefer a different tile (e.g., west edge probe, mem_0167) over repeating the same two-tile swap.
