"""bounded_unstick_sweep_pos_verify

Hard-bounded direction sweep for when the agent is stuck and emitting unparsed or garbled reasoning. Cycles DOWN/LEFT/RIGHT/UP, checks position after each press, and stops as soon as the position changes or after max_steps. Used to escape a stall without relying on reasoning output.

effectiveness: high
"""
