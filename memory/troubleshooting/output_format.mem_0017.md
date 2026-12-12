# Tool-call response parse failure

Steps 157-158 recorded an unparsed response object instead of a reasoning string or action. If this happens, re-issue the last intended button press (for example, A to advance dialogue) rather than stalling.
