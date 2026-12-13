"""low_hp_stalled_prioritize_heal_then_direct_press

When HP is critical (under about 15%) and the agent produces no useful output for several consecutive steps, stop deliberating. Immediately issue a bounded direct press to move, then re-check state. Do not repeat tool-call-only steps without pressing a button.

effectiveness: medium
"""
