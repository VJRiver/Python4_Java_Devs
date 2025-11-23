temperature = 20
rain = False
if temperature > 19 and rain == False:
    print("It's fine")

mood = "good" if not rain else "bad"
print(mood)

print(temperature, rain, mood)