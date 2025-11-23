import numpy as np

values = np.arange(0,10,1)
print(values)

# These operations aren't altering the original array, but they create a new one that we can store. The operations are performed on each of the array's items
print(values + 2)
print(values * 3)
print(values ** 2)
print(values)
print('------------------------------------------------------------------------------')

# Let's alter the original array by performing an operation and storing the result in the original array
values -= 20
print(values)