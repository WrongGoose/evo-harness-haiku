"""route22_ledge_north_avoid_idle

On Route22 with one-way ledges along rows 13 and 11, it avoids repeated UP presses into ledges. It moves RIGHT or LEFT along the current row to find a gap, verifying each step. It then presses UP only after the column changes. It stops once a northward move succeeds or after a bounded number of attempts.

effectiveness: medium
"""
