# Viridian (18,10) repr loop, steps 17951-18000

Roughly 50 consecutive steps at Viridian (18,10) returned repr/unparsed output with 'Context: dialogue' or 'overworld'. Only occasional press_buttons calls broke the pattern, and the position did not change. When the response is unparsed, do not re-deliberate. Issue one press_buttons call immediately. If coordinates stay at (18,10) after a dialogue advance, step DOWN to (18,11) and then try a different direction (not UP) before retrying the north exit.
