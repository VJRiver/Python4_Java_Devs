# Creating a list of random words
words1 = ["it", "was", "the", "best", "of", "times"]
# We add a condition (if) to filter our list and copy only items with len >3
words2 = [w for w in words1 if len(w) > 3]
# We should only see the words "best" and "times" in our new list
print(words2)
# Add items to a new list, items with length > 3 should be added in uppercase
words3 = [w.upper() if len(w) > 3 else w for w in words1]
# We should only see the words "best" and "times" in uppercase
print(words3)