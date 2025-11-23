data1 = b'Hello'
print(data1)
print(type(data1))

data2 = bytearray([0xFF, 1, 2, 3, 4])
print(data2)
print(type(data2))

# Saving the binary array (data1) as text
with open("venv/Python4Java_developers/Representing Binary Files/temp.txt", "wb") as file:
    file.write(data1)
# If we want to read a binary file, we would use "rb"
with open("venv/Python4Java_developers/Representing Binary Files/temp.txt", "rb") as file:
    lines = file.read()
    print(lines)

# If we want to write the bytearray in a new file as binary
with open("venv/Python4Java_developers/Representing Binary Files/temp2.txt", "wb") as file:
    file.write(data2)

# If we want to read the binary file as binary
with open("venv/Python4Java_developers/Representing Binary Files/temp2.txt", "rb") as file:
    lines = file.read()
    print(lines)



