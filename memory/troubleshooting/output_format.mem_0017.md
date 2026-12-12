# Tool-call response parse failure

Tool-call response parse failure is recurring. In Route22 steps 951-1000, most turns returned a raw ResponseAdapter object instead of text. When this happens, take a concrete move action instead of waiting for a clean plan.
