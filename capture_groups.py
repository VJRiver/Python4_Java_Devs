import re
print(__name__)
text = "ID: 123 Some Corp. Serial: 3456789"
# Let's say we want to get the numbers. We use \d to match numbers

# .*\d{3}: Searches for the FIRST sequence of characters (.*?) that ends with exactly three digits (\d{3}).
# The '?' makes the search 'lazy', taking the minimum number of leading characters.
result = re.match(r".*?(\d{3}).*?(\d+)", text)
if result is None:
    print("No match")
else:
    print(result.group(1))
    print(result.group(2))
