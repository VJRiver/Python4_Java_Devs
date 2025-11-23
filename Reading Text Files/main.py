file = open("venv/Python4Java_developers/Reading Text Files/test.txt")   # We can use relative addressed or absolute. This test.txt is in the same line as main.py which is this python file

# lines = file.readlines() # We get a list of all lines in the txt file

lines = file.read().splitlines()

print(lines)    # It includes '\n' at the end of each item

file.close()
