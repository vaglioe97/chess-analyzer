'''nums= [2, 7, 11, 15]
target = 9


for i in range (len(nums)):
    for j in range(i + 1, len(nums)):     
        if  i != j and nums[i] + nums[j] == 9  :
            print(i, j)  '''


#1. He buscado tipo posibles puestos pero no he encontrado demasiado en concreto. 
#2. He visto rangos aprox de salarios. 
#3. Que opina de los internships? 




# =========================
# 6) LOOPS - FOR
# =========================
# TODO 6.1: Imprime del 1 al 10 usando range
# TODO 6.2: Imprime los números pares del 0 al 20
# TODO 6.3: Dada la lista nums = [3, 10, 4, 7, 2], imprime cada número y su cuadrado

'''for numbers in range(1, 11, 1):
    print(numbers)

for even in range(0, 21, 2):
    print (even)

nums = [3, 10, 4, 7, 2]

total = 0 
for n in range(len(nums)): 
    total = total + nums[n]
    print (n, total )
    

# =========================
# 7) LISTAS (acceder, modificar, len)
# =========================
nums = [3, 10, 4, 7, 2]

# TODO 7.1: Imprime el primer elemento y el último elemento
# TODO 7.2: Cambia el segundo elemento a 99 y muestra la lista
# TODO 7.3: Imprime el largo de la lista con len()
# TODO 7.4: Recorre la lista y calcula la suma total de sus elementos

total = 0
for i in nums:
    total = total + i
print(total)

# Start by supposing that index 0 is the largest, If index x is > x 



max_value = nums[0]
max_index= 0

for n in range(len(nums)):
    if nums[n] > max_value:
        max_value=nums[n]
        max_index = n
print(max_index)

🧠 ¿Qué es i?

Cuando escribes:

for i in range(len(nums)):


Python hace esto por ti:

i = 0
i = 1
i = 2
i = 3
i = 4


Uno por uno.

Tú no lo cambias.
El for lo hace automáticamente.
  



nums = [3, 10, 4, 7, 2]
smallest_value = nums[0]
smallest_index = 0

for i in range(len(nums)):
    if  nums[i] < smallest_value:
        smallest_value = nums[i]
        smallest_index = i
print(smallest_index)


# =========================
# 9) FUNCIONES (lo que te cuesta, pero aquí lo dominamos)
# =========================
# TODO 9.1: Crea una función greet(name) que devuelva "Hello, <name>!"
# TODO 9.2: Crea una función calculate_total_cost(price, quantity) que retorne price * quantity
# TODO 9.3: Llama calculate_total_cost(1.50, 10) y guarda en apples_total_cost
# Luego imprime: "The total cost for apples is $X"

# TODO 9.4: Crea una función is_even(n) que retorne True si es par, False si no
# TODO 9.5: Usa is_even con números del 1 al 10 y cuenta cuántos pares hay

def greet(name):
    return (f"Hello {name}!")

name = "Emanuel"

message = greet(name)
print(message)




def calculate_total_cost(price, quantity):
    return price * quantity

apples_total_cost = calculate_total_cost(1.50, 10)
print(f"The total cost for apples is: {apples_total_cost}")



def is_even(n):
    return n%2 ==0
count = 0
for n in range(1,11):
    if is_even(n):
        count = count + 1

print(count)



nums = [3, 7, 2, 15, 5]

found = False

for n in nums:
    if n > 10:
        found = True

print(found)



numbers = range(1,11)
for n in range(len(numbers)):
    print(n, numbers[n])

🧩 Paso 1 — valores de las piezas

Crea este diccionario:

piece_values = {
    "P": 1,
    "N": 3,
    "B": 3,
    "R": 5,
    "Q": 9,
    "K": 0
}


Eso nos dice cuánto vale cada pieza.

🧩 Paso 2 — función base

Crea una función vacía:

def analyze_position(position):
    pass

🧩 Paso 3 — dentro de la función

Dentro de esa función crea dos acumuladores:

white_total = 0
black_total = 0

🧩 Paso 4 — recorrer la posición

Dentro de la función, haz un loop:

for piece in position:
    ...


Y dentro extrae:

el color (w o b)

el tipo de pieza (P, N, etc.)

Pista:

color = piece[0]
ptype = piece[1]




    '''
#CHESS PROJECT: PIECE VALUE CALCULATOR

#Steps: We first assign the value of the pieces: 
pieces_value = {
    "P" : 1,
    "N" : 3,
    "B" : 3, 
    "R" : 5, 
    "Q" : 9, 
    "K" : 0

}
#2. Create de function where we start creating two accumulators in order to start counting from 0 on each color. 
#3. Create a loop to assign the position of the color and type of piece. 
#4. Assign the value of the pieces based on the [1] position from the directory previously defined.
#5. Create new loop to display the total of the white pieces and total of black pieces
#6. Print the results for each color and their total
#7. Run the function using the variable "position" that can be changed by the user. 
# *Positions can be obtained from chess databases like chessbase, lichess, chess.com, etc.

# **“I created a function that receives a simplified chess position as a list of pieces like ‘wP’, ‘bQ’.
#Each piece encodes color and type.

#Inside the function I use two accumulators, one for white and one for black.

#I loop over the list, extract the color and the piece type from each element, look up its value in a dictionary, and add it to the corresponding accumulator.

#At the end, the function outputs the total material for each side, which can be used to evaluate who is ahead.”**
'''
def analyze_position(position):
    white_total= 0
    black_total = 0
    for piece in position:
        color = piece[0]
        ptype = piece[1]
        
        value= pieces_value[ptype]

        if color == "w":
            white_total = white_total + value
        else: 
            black_total = black_total + value
    print("White:", white_total)
    print("Black:", black_total)

position = ["wP", "wQ", "bP", "bB", "bP", "wQ", "wQ"]
analyze_position(position) 
'''

def sign(n):
    if n>=0:
        return "positive"
    else: 
        return "negative"

print(sign(5))


nums= [4,52222,2,924,8,89,923]
def index_of_largest(nums):
    largest_value = nums[0]
    largest_index = 0
    for n in range(len(nums)):
        if nums[n] > largest_value:
            largest_value = nums[n]
            largest_index = n

    return largest_index

print(index_of_largest([9,3,6,2,54,98,2,1,4,5,7]))