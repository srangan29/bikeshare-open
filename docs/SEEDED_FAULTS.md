\# Seeded Faults



Fault 1: Forbidden column re-included

Change: In `src/features.py`, bypassed the FORBIDDEN filter to allow `registered` back into the feature set.

Result: FAILED tests/test\_leakage.py::test\_no\_forbidden\_features - AssertionError: forbidden columns in feature set: {'registered'}



Fault 2: Missing `.shift(1)` on rolling feature

Change: Removed `.shift(1)` from the `cnt\_roll\_7` calculation in `src/features.py`, so the rolling mean includes same-day data.

Result: FAILED tests/test\_contract.py::test\_only\_expected\_rows\_are\_dropped - AssertionError: lost 34 rows; expected at most 14



Fault 3: Weather encoder's raise removed + BAD label removed from WEATHER\_ORDER

Change: Commented out the `raise ValueError` in `encode\_weather`, and removed `"BAD": 2` from `WEATHER\_ORDER` in `src/config.py`, so real BAD-weather days silently map to NaN and get dropped.

Result: FAILED tests/test\_leakage.py::test\_rolling\_mean\_excludes\_today - assert np.float64(4289.0) == 4323.714285714285 ± 0.00432371



Fault 4: a file got copied into protected raw data, undetected, because the deny rule only blocks the Edit/Write tools, not Bash commands

Would've been caught by a PreToolUse hook on Bash commands, filesystem permissions like chmod -w/read-only on Windows, or a hash check at the start of make data.





