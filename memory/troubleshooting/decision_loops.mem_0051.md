# Hard rule: 3 unparsed turns -> press_buttons immediately

Hard rule: after 3 unparsed or non-action turns, emit press_buttons immediately with a concrete button list. Do not keep reasoning. Observed failure (steps 3551-3600+): the reasoning field contains a raw object repr and no action is executed, so the loop continues. If this persists, switch to a fresh explicit press_buttons call every turn rather than waiting for a parse.
