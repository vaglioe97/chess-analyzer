def count_white(game):
    count=0
    for piece in game:
        if piece[0] == "w":
            count = count + 1
    return count
            
            

def count_black(game):
    count=0
    for piece in game:
        if piece[0] == "b":
            count = count + 1
    return count


game =  ["wP", "bP", "wQ", "bR", "wP", "bN"]
print (count_white(game))
print(count_black(game))


pieces_value= {
    "P": 1,
    "N": 3,
    "B": 3,
    "R": 5,
    "Q": 9,
    "K": 0
}

def count_material(game):
    white_material = 0
    black_material = 0
    for value in game:
        color = value[0]
        ptype= value[1]

        piece_value = pieces_value[ptype]
        if color == "w":
            white_material+=  piece_value
        else:
            black_material+= piece_value
    return white_material, black_material

print(count_material(game))

def material_balance(game):
    white_material, black_material= count_material(game)
    balance = white_material - black_material
    return balance


print(material_balance(game))

def count_piece_type(game, ptype):
    total = 0
    for piece in game:
        if piece[1] ==ptype:
            total = total+1
    return total


        
    
print (count_piece_type(game, "Q"))



class Dog:
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age
    def bark(self):
        return(f"{self.name} says woof!")

my_dog = Dog("Buddy", "Golden", 3)
print(my_dog.bark())

nums = [1,4,5,6]
target = 11
for i in range(len(nums)):
    for j in range(i +1, len(nums)):
        if nums[i] + nums[j] == target:
            print(i, j)

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Woof"

print(Dog().sound())  # Woof