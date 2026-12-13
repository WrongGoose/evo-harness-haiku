# Canonical repr-stall recovery (supersedes overlapping stall entries)

Canonical repr-stall rule: when reasoning shows a ResponseAdapter repr or tool_calls returns no parsed action, the next turn must be a press_buttons call with a single direction. Do not write further analysis first. Supersedes the per-tile stall entries (mem_0221, mem_0237, mem_0225, mem_0213, mem_0229, mem_0239, mem_0241, mem_0231, mem_0174, mem_0234).
