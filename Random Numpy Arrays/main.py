import numpy as np

# Creates a single random number
values1 = np.random.rand()
print(values1)

# Creates a one-dimension array of 3 random numbers
values2 = np.random.rand(3)
print(values2)

# Creates a 3 dimension array of 2 random numbers
values1 = np.random.rand(3,2)
print(values1)

# Creates two two-dimension arrays
values1 = np.random.rand(2,2,2)
print(values1)

# Create a random number generator and use it for generating pseudo random numbers
rng = np.random.default_rng()

# Create 10 values with standard normal distribution
values1 = rng.standard_normal(10)

# Create 10 values with standard gamma distribution
values1 = rng.standard_gamma(10)

# We can also reshape an array. Let's create a 4x3 array and reshape it to 2*6
values2 = rng.standard_normal((4,3))
print("values2 --> ")
print(values2)

print("Reshaped values2 -->")
print(values2.reshape(2,6))