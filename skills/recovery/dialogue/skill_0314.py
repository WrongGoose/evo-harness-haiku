"""unparsed_output_plain_press_every_third

When the model emits unparsed tool_call responses (no usable action), force a plain-text press_buttons at least once every 3 steps. Prevents the 50-step no-action stall seen in ViridianCity. Use with a stated target direction.

effectiveness: medium
"""
