# Route22 (3,14) unparsed stall, steps 4765-4800+

At Route22 (3,14), tool_calls outputs went unparsed for about 35 consecutive steps with no button press. Long reasoning at step 4784 ended in a press that was never sent. Rule: if the last 2 turns were unparsed, send press_buttons immediately with a single direction and keep reasoning to one or two lines.
