# Act after repeated unparsed or no-move turns

Act after repeated unparsed or no-move turns. Concrete rule: after 2 consecutive unparsed or no-move turns, switch to press_buttons with one direction and verify the Coords change. Repeated tool_calls with no coordinate change (seen at Route22 16,9 for 50+ steps) means the loop breaker has not been applied.
