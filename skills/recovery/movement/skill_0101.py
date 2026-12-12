"""idle_tool_loop_verified_press_sweep

Breaks an idle tool_call loop where the position is unchanged across several steps. It presses each direction directly with press_buttons, verifies the position after each press, and stops on the first real move. Directions already known blocked can be excluded via args. Use it whenever coordinates stay the same for 3+ steps.

effectiveness: high
"""
