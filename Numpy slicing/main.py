import numpy as np

values = np.arange(0,16,1).reshape(4,4)
print(values)
print()

# Simple slicing, first two rows
print(values[:2])
print()

# Slicing with step 2 to get the 1st and 3rd rows
print(values[::2])
print()

# Getting columns 1 and 2 from rows 0 and 3 (step 2). The third argument (1:3) specifies we only want columns [1] and [2] (column 3 is not included)
print(values[::2,1:3])
