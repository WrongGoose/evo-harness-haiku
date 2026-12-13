# Canonical repr-stall recovery (supersedes overlapping stall entries)

Canonical Viridian repr-stall recovery. Trigger: consecutive turns with ResponseAdapter/unparsed output at the same tile. Action: press_buttons immediately in a direction not tried last from that tile. Do not re-deliberate or re-issue tool_calls. Supersedes mem_0213, mem_0221, mem_0225, mem_0233.
