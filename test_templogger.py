# Run from this folder with:  python3.14 test_templogger.py
# microbit.py and log.py (the fakes) must be in this folder too.
from templogger import c_to_f, moving_average, trend, Summary

# c_to_f
assert c_to_f(100) == 212
assert c_to_f(-40) == -40

# moving_average
averages = moving_average([1, 2, 3, 4], 2)
assert next(averages) == 1.5 # it's a generator
assert list(averages) == [2.5, 3.5]
assert list(moving_average([1, 2], 3)) == []

# trend
assert trend([20, 20, 20, 24, 24, 24], 3, 0.5) == "warming"
assert trend([24, 24, 24, 20, 20, 20], 3, 0.5) == "cooling"
assert trend([20, 21, 20, 21, 20, 21], 3, 0.5) == "steady"
assert trend([20, 21], 3, 0.5) == "?"

# Summary
s = Summary()
try:
    s.mean()
except ValueError:
    pass
else:
    raise AssertionError("mean() of nothing should raise ValueError")
for t in [22, 25, 19]:
    s.add(t)
assert s.mean() == 22
assert str(s) == "min 19 max 25 mean 22.0"

# TODO: add at least 2 asserts of your own for every function you wrote.

print("All tests passed!")
