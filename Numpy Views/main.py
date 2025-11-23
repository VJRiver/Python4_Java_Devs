import numpy as np

values = np.arange(16).reshape(4,4) * 10
print(values)
print()

# Create a view. This is not a copy of the original array and does not modify it
# Let's get all numbers in the [1] and [2] columns and save it in a view
view = values[:, 1:3]
print(view)
print()
print(values)
print()

# Multiply the view by zero
view *= 0
print(view)

