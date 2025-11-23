import re
menu = """
1. Fish
2. Potatoes
3. Bread
4. Peppers
"""
# We want to get the numbers (\d+ = one or more numbers)
# With search:
result = re.search(r"(\d+)\.", menu)
print(result.groups())

# With findall
result = re.findall(r"(\d+)\.", menu)
print(result)

# If we want to get the full menu items in groups (w is for word)
result = re.findall(r"(\d+)\.\s+(\w+)", menu)
print(result)