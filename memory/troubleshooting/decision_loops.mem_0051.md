# Hard rule: 3 unparsed turns -> press_buttons immediately

Hard rule: 3 unparsed turns -> press_buttons immediately. Evidence: Route22Gate steps 3252-3300 produced about 35 consecutive unparsed tool_calls at (4,4) and (4,2) with no recovery. Do not wait for a parse; send a press_buttons action on the next turn after any unparsed response.
