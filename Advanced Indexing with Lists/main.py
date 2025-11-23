import numpy as np

# Creating 4*4 array
values = np.arange(16).reshape(4,4)
print("Original array")
print(values)
print()

# Selecting only rows [0] and [2]
print("Only rows [0] and [2] --> values[[0,2]]")
print(values[[0,2]])
print()

# Selecting COLUMN [0] and [2] and all of the values from these columns
print("Columns [0] and [2] with all of their values --> values[:, [0,2]]")
print(values[:, [0,2]])
print()

# Selecting individual values (I want arbitrary values: 0, 8, 10 and 13)
print("For arbitrary values, we would pick them one by one mapping rows and columns: values[[0,2,2,3],[0,0,2,1]]")
print(values[[0,2,2,3],[0,0,2,1]])
