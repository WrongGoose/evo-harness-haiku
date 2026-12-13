# Row 15 westward loop: press every 3rd unparsed turn

Steps 6651-6700 on Route22 row 15 (x=9 to 7): about 20 consecutive tool_calls with unparsed ResponseAdapter output, then one press_buttons LEFT. Each press moves exactly one tile. Do not wait for a parse. After 3 consecutive ResponseAdapter/tool_calls turns, send press_buttons LEFT immediately, then repeat until the target x is reached (for Viridian, continue west along row 15 then north at x=4 per mem_0058/mem_0061).
