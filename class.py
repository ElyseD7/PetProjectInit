from threading import Thread
from time import sleep
import random


class Pet:                                  
    def __init__(self, name, money, energy, hunger, hp): 
        self.name = name                    
        self.money = money
        self.energy = energy
        self.hunger = hunger
        self.hp = hp
    def show_stats(self):
        print(name + " has the following stats:")
        print(f'{pet.money} money')
        print(f'{pet.energy} energy')
        print(f'{pet.hunger} hunger')
        print(f'{pet.hp} hp')
    def buy(self, item):
        self.inventory.append(item)
        print(self.inventory)
    def eat(self):
        self.hunger -= 5


name = input("Choose the name of your pet: ")
pet = Pet(name, 100, 100, 5, 100)

while pet.hp > 0:
    pet.show_stats()
    sleep(2)
    print("amazing")