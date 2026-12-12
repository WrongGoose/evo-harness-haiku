# Route22 (13-14,12) parse-failure stall, steps 1751-1800

Steps 1751-1786: about 35 turns at (13,12) returned unparsed ResponseAdapter output with no button press. Recovery came only when the agent issued press_buttons RIGHT (step 1787), which moved it to (14,12). At (14,12), (14,11) is a wall. Gate is at (8,5). Rule: after 2 consecutive unparsed turns, send press_buttons in a direction that is not the one just blocked, without further map analysis.
