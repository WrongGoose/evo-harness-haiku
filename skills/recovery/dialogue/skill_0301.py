"""unparsed_loop_bounded_dialogue_exit_verified

When reasoning is unparsed or tool calls return no output while context is 'dialogue', directly alternate A and B presses (bounded) until the game state leaves dialogue. Verifies exit via state_text, then returns the position so the caller can route around the trigger tile instead of stepping back into it.

effectiveness: high
"""
