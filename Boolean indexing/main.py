import numpy as np

# Creating 4*4 array
values = np.arange(16).reshape(4,4)
print("Original array:")
print(values)
print()

# Obtaining only multiples of 5 from the Original array
print(values[values % 5 == 0])
print()

rng = np.random.default_rng()
numbers = rng.standard_normal(50)
# The mean is close to zero
print("Mean of the standard deviation")
print(numbers.mean())
print()

# Only positive values
positives = numbers[numbers > 0]
# Mean of the positive numbers
print("Mean of the positive numbers of the standard deviation")
print(positives.mean())

print(values[:4:2])