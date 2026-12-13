# Hard rule: 3 unparsed turns -> press_buttons immediately

Hard rule (confirmed failing at steps 6851-6900): after 3 unparsed or no-move turns, send press_buttons immediately. Repeated tool_calls without a parsed result are a stall, not progress. Previous stall rules were not enforced, so treat this as mandatory.
