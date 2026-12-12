# Tool-call response parse failure

Tool-call response parse failure. Symptom: Reasoning field shows a raw object repr (e.g. 'ResponseAdapter object at 0x...') and the action repeats as tool_calls with no movement. Fix: write plain-text reasoning, then issue exactly one tool call per turn. If this repeats 3+ times, switch to press_buttons with a direction (see mem_0048).
