'''
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

d = Dog()
d.speak()



class Engine:
    def start(self):
        print("Electric engine started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
CLASS + OBJECT
car = Car()
car.drive()


class Dog:
    def bark(self):
        print("Woof")

d = Dog()
d.bark()




Instance Variable
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(self.name + "says woof")

d1 = Dog("Buddy")
d2 = Dog("Rocky")

d1.bark()
d2.bark()

INHERITANCE: 
class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    pass

d= Dog()
d.speak()


COMPOSITION: 


class Engine:
    def start(self):
        print("Engine started")

class Car: 
    def __init__(self):
        self.engine = Engine()

    def drive (self):
        self.engine.start()

car = Car()
car.drive()



import random

class RandomStrategy:
    def choose_move(self, moves):
        return random.choice(moves)

class AlwaysE4Strategy:
    def choose_move(self, moves):
        if "e4" in moves:
            return "e4"
        return moves[0]

class Player:
    def __init__(self, name, strategy):
        self.name = name              # property
        self.strategy = strategy      # composition: Player HAS a Strategy

    def play(self, moves):
        move = self.strategy.choose_move(moves)  # polymorphism aquí
        print(f"{self.name} plays {move}")

moves = ["d4", "e4", "Nf3"]

p1 = Player("White", RandomStrategy())
p2 = Player("White", AlwaysE4Strategy())

p1.play(moves)
p2.play(moves)


class Dog:
    def bark(self):
        print("Woof")

d = Dog()
d.bark()

class Dog: 
    def __init__(self,name):
        self.name = name

    def bark(self):
        print(self.name + "says woof")

d = Dog("Buddy")
d.bark()

class Cat:
    def meow (self):
        print("Meow")

c = Cat()
c.meow()


class Person: 
    def __init__(self, name):
        self.name = name

p = Person("Emanuel")
print(p.name)



class Box:
    def __init__(self, color):
        self.color = color 

b=Box("red")
print(b.color)




class Counter:
    def __init__(self):
        self.count = 0
    def add(self):
        self.count = self.count + 1

c = Counter()
c.add()
c.add()
print(c.count)



class Light: 
    def __init__(self):
        self.on = False
    
    def switch(self):
        self.on = True

l = Light()
l.switch()
print(l.on)



class Car:
    def drive(self):
        print("Driving")

c = Car()
c.drive()


class Player:
    def __init__ (self,  score):
        self.score = score

p = Player(10)
print(p.score)



class BankAccount:
    def __init__(self, money):
        self.money = money 
    
    def deposit(self):
        self.money = self.money + 10

b = BankAccount(50)
b.deposit()
print(b.money)




class Dog: 
    def __init__ (self, name):
        self.name = name

    def say_name(self):
        print(self.name)

d = Dog("Rex")
d.say_name()



class Counter:
    def __init__(self):
        self.count = 0

    def add(self):
        self.count = self.count + 1

c = Counter()
c.add()
c.add()
c.add()
print(c.count)



class Light: 
    def __init__(self):
        self.on = False
    
    def switch(self):
        self.on = True

l = Light()
print(l.on)
l.switch()
print(l.on)



class Player: 
    def __init__(self, score):
        self.score = score
        

    def add_points(self):
        self.score = self.score +5

p1 = Player(10)
p1.add_points()
print(p1.score)



class Box: 
    def __init__ (self, color):
        self.color = color

    def describe(self):
        print("This box is", self.color)

c = Box("red")
c.describe()


class Counter:
    def __init__(self, start):
        self.count = start

    def add(self, num):
        self.count = self.count + num

c = Counter(6)
c.add(5)
print(c.count)



class Light:
    def __init__(self):
        self.on = False

    def turn_on(self):
        self.on = True

l = Light()
l.turn_on()
print(l.on)






n = 0 
 

while n< 5:
    n = n+1    
    print(n)

   

class Team:
    def __init__(self):
        self.players = []

    def add_player(self, name):
        self.players.append(name)

    def count_players(self):
        count = 0
        for p in self.players:
            count = count + 1
        print( count)

t = Team()
t.add_player("Alice")
t.add_player("Bob")
t.add_player("Charlie")

t.count_players()



class Name:
    
    def __init__ (self):
        self.names = ["Emanuel", "Andres", "David", "Sergio", "Pablo"]

    def add_name(self, name): 
        self.names.append(name)
       

    def show_names(self):  
        for n in self.names:
            print(n) 
        


n = Name()
n.add_name("Emanuel")
n.add_name("Javier")
n.add_name("Xavi")
n.show_names()



def max_number(a, b):
    """
    We need to use an if condition in order to return the max value from 2 variables.

    
    :param a: 1
    :param b: 2
    """
    if a>b:
        return a
    elif a = b:
        return 
        return b

print( max_number(3,3))


d = "DOG"

for l in d:
    print(l)


 '''
values = {"A": 1, "B": 2, "C": 3}
s = "ABC"

print("Index | Letter | Value")

for i in range(len(s)):
    print(i, "   |   ", s[i], "   |   ", values[s[i]])