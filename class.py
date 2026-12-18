class Pet:                                  
    def __init__(self, name, money, energy, hunger, hp): 
        self.name = name                    
        self.money = money
        self.energy = energy
        self.hunger = hunger
        self.hp = hp

name = input("Choose the name of your pet: ")
pet = Pet(name, 100, 100, 100, 100)
print(name + " has the following stats")

print(name)