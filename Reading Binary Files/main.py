with open("venv/Python4Java_developers/Reading Binary Files/test1.bin", "rb") as file:
    data = file.read(3)
    print(data)

with open("venv/Python4Java_developers/Reading Binary Files/test2.bin", "rb") as file:
    data = file.read(3)
    print(data)

with open("venv/Python4Java_developers/Reading Binary Files/test2.bin", "rb") as file:
    data = file.read()
    print(data)

print(data[4])
print(data[0])
print(len(data))

for i in data:
    print(i)