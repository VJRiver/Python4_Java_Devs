distance = 1.234
height = 6.487
# Using fstrings without further formatting
print(f"Distance: {distance}, height: {height}")
# Using fstrings and formatting the number of decimals (similar to Java)
print(f"Distance: {distance:.2f}, height: {height:.2f}")

# Using the format method:
print("Distance: {}, height: {}".format(distance, height))
print("Distance: {1}, height: {0}".format(height, distance))
print("Distance: {1:.2f}, height: {0:.2f}".format(height, distance))
print("Distance: %.2f, height: %f" %(distance, height))
# Without raw string
print("one\ntwo")
# With raw string
print(r"one\ntwo")