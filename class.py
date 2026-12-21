import time

class Pet:                                  
    def __init__(self, name, money, energy, hunger, hp): 
        self.name = name                    
        self.money = money
        self.energy = energy
        self.hunger = hunger
        self.hp = hp

name = input("Choose the name of your pet: ")
pet = Pet(name, 100, 100, 100, 100)

def show_stats(self):
    print(name + " has the following stats:")
    print(f'{pet.money} money')
    print(f'{pet.energy} energy')
    print(f'{pet.hunger} hunger')
    print(f'{pet.hp} hp')

show_stats(pet)