# Ek Car class banao:
# 1. __init__() mein brand aur model lo.
# 2. display() naam ka method banao.
# 3. Method dono values print kare.
# 4. car1 object banao aur display() call karo.

class Car:
    def __init__(self , Car_name , Model):
        self.car =  Car_name
        self.model = Model
    def display(self):
        print(f"Car Name : {self.car}")    
        print(f"Car Model : {self.model}")    

c1 = Car("Toyota" , 2008)

c1.display()
