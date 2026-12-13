"""low_hp_pokecenter_priority_guard

When the lead Pokemon is critically low (for example 3/24 HP), stop normal route progress and head to the nearest known Pokecenter (Viridian) instead of looping. Rule: if HP is below 25% and no Pokecenter route is being executed, switch to heal-navigation first. Use a verified step loop that checks position after each move and escalates to the unstick sweep if the position does not change for 3 consecutive presses.

effectiveness: medium
"""
