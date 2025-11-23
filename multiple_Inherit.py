class Car:
    def start(self):
        print("Car starting")

class Alarm:
    def on(self):
        print("Alarm on")

class safeCar(Car, Alarm):
    pass

s = safeCar()
s.start()       # Method inherited from Car
s.on()          # Method inherited from Alarm