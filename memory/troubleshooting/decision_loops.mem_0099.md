# Consolidated stall rule (unparsed repr output)

Canonical stall rule: when tool_calls returns an unparsed ResponseAdapter repr, call press_buttons on the first unparsed turn, then continue. Ignore the other repr-stall variants; this rule covers all of them.
