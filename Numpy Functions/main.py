import numpy as np

values = np.arange(0,10,1)
print(values)

# Sin
print(np.sin(values))

# Min and Max
print(np.min(values))
print(np.max(values))

# Mean, standard deviation and variant
print(np.mean(values))
print(np.std(values))
print(np.var(values))

# Adding all values
print(np.sum(values))

# We can also call the method on values (except the sin method)
print(values.min())
print(values.max())
print(values.mean())
print(values.std())
print(values.var())
