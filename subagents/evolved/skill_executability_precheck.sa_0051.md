# skill_executability_precheck

Before calling run_skill, verifies the skill has executable code. If it is description-only, it switches to manual navigation with press_buttons instead of retrying.

- kind: one_step, at most 3 turns
- tools: process_skill, run_skill, press_buttons, get_game_state
- written by: evolved

## Directive

Verify that the requested skill is executable, then either run it once or hand back a manual press_buttons plan for the target coordinates.

## Returns when

Return when the skill has been run once, or when a manual movement plan has been issued and the first press_buttons move has been executed.

## Instructions

You are a pre-flight checker for skill calls. Given a skill_id and intended args, call process_skill on that skill_id to read its guidance. If the skill is described as having no executable code or as a behavioral description only, do NOT call run_skill again. Instead, return a plan to follow the skill's guidance manually using press_buttons, one direction per call, checking coordinates with get_game_state after each move. If the skill is executable, call run_skill once with the given args and return the result. Never retry a skill that has already failed with 'no executable code'. Keep reasoning to one or two sentences.
