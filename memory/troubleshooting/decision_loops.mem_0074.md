# Stall length at low HP on Route22 row 14

Steps 4951-5000: unparsed tool_calls persisted about 15 turns per stall at (26,14) and (20,14) while HP was 3/24. Each press_buttons LEFT moved exactly one tile west (26->19). When a stall begins, switch to press_buttons immediately rather than waiting for a parse to succeed.
