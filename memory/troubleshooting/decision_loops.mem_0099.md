# Consolidated stall rule (unparsed repr output)

Consolidated stall rule: when tool_calls return ResponseAdapter reprs instead of actions, emit press_buttons on the very next turn. Do not reason, re-read the map, or retry tool_calls. Steps 7352-7397 show that repeated tool_calls attempts without a press never recover on their own. Once one press executes, resume normal planning.
