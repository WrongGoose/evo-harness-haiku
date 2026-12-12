"""bounded_npc_trigger_probe

Tries each unvisited interactable target at most twice, in a fixed order, instead of re-pressing A on the same object. Use when a story trigger (such as an NPC appearing) is unknown. Records which targets were tried so the agent does not loop.

effectiveness: low
"""
