"""no_output_position_unstick_sweep_code

Code-only unstick when tool calls return no usable action. Cycles through directions, pressing one at a time and checking position after each press, and stops on the first tile change. Bounded by max_tries so it cannot loop forever. Does not depend on model reasoning.

effectiveness: high
"""
