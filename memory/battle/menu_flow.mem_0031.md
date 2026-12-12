# Battle input sequence wasted steps

In a wild battle, the reliable sequence is: A to advance intro text, A on FIGHT, A on SCRATCH (or the highlighted move), then A through result text. Steps 1164-1193 repeated FIGHT and SCRATCH presses many times because the agent lost track of which menu was open. Check the menu state from the last result before choosing the next input, and do not re-press FIGHT while the move menu is already open.
