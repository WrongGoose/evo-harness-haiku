# Consolidated stall rule (unparsed repr output)

If reasoning shows '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object>' on 2 consecutive turns, stop reasoning and call press_buttons immediately with one direction. Do not re-read the map at low HP. Observed failure: steps 7052-7089 at Route22 (6,14) ran ~35 unparsed tool_calls before any press. Repeat the press every 3rd unparsed turn until a parsed reasoning appears.
