import numpy as np

values1 = np.array([1,2,3], dtype=np.int32)

# We can access individual items with the index notation
print(values1[2])

# We can print the shape of the array, which prints as a tuple, it is like the number of rows and columns. For unidimensional arrays, the number of columns will be empty
print(values1.shape)

# Number of dimensions
print(values1.ndim)

# Data type
print(values1.dtype)

# Length
print(len(values1))
print('----------------------------------------------------------')

# Example of multidimensional array
values2 = np.array([[2.0, 5.4],[4.6,8.5],[6.1,7.9]], dtype=np.float64)

# Access to individual item
print(values2[2])
# Shape 
print(values2.shape)
# Number of dimensions
print(values2.ndim)
# Data type
print(values2.dtype)
# Length
print(len(values2))