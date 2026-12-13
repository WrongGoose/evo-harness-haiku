# Unparsed-turn rule is not firing: act on the 3rd turn

Steps 21751-21800 show ~45 consecutive tool_calls turns with ResponseAdapter repr output and no action. The existing rule (3 unparsed turns -> press_buttons) was not applied. On any 3rd consecutive unparsed turn, immediately send press_buttons with a single direction that has verified passage (last verified: RIGHT on row 10). Do not write a rationale first.
