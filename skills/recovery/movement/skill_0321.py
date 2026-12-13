"""loop_detected_escalate_to_map_exit

Used when the bounded unstick sweep fails and the same tile repeats for 20+ steps. Reads get_map_data, identifies warps or exits, and plans a route to the nearest exit, pressing one direction per step and verifying position. Prevents the agent from re-issuing the same non-moving actions in a single location. This is a design note: implement BFS over map grid toward warps and verify position each step.

effectiveness: medium
"""
