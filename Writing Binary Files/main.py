data1 = b"Hello"
print(data1)
print(type(data1))

data2 = bytearray([0xFF,1,2,3,4])

with open("venv/Python4Java_developers/Writing Binary Files/test1.bin", "wb") as file:
    file.write(data1)

with open("venv/Python4Java_developers/Writing Binary Files/test2.bin", "wb") as file:
    file.write(data2)