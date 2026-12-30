# Ek Vehicle parent class banao:

# - Method: start() → "Vehicle Started" print kare.

# Ek Bike child class banao:
# - Vehicle se inherit kare.
# - Method: ride() → "Bike is Riding" print kare.
# Object b1 bana kar dono methods call karo.

class vehicle():
    def start(self):
        print("Vehicle Started..!")

class bike(vehicle):
    def ride(self):
        print("Bike is Riding")   

b1 = bike()
b1.start()
b1.ride()          
