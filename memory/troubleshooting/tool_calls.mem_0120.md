# press_buttons argument format

When a turn returns a ResponseAdapter repr, the tool call was not parsed. Do not write the button as a quoted literal string inside the reasoning. Emit one valid press_buttons call with a plain list of button names, e.g. ['left'] or ['up'], and keep the reasoning to one sentence. If the repr persists for 3 turns, switch to a different direction from the last good move. Verify the format once at a safe tile before relying on it again.
