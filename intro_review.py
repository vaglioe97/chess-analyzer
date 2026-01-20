"""
INTRO REVIEW PACK — Emanuel
Archivo único: intro_review.py
Objetivo: repasar TODO lo básico de Python (print, variables, input, if/else, loops, listas, dicts, funciones).
Instrucciones:
- Haz una sección a la vez.
- No borres secciones anteriores.
- Usa prints para verificar que todo funciona.
"""

# =========================
# 0) WARM-UP (print)
# =========================
# TODO 0.1: Imprime "Hola Emanuel" y en otra línea "Hoy practico Python"
# TODO 0.2: Imprime tu nombre, tu edad (un número) y tu país en una sola línea usando f-string

print("Hola Emanuel")
print("Hoy practico Python")


# =========================
# 1) VARIABLES Y TIPOS
# =========================
# TODO 1.1: Crea variables:
# - name (str)
# - age (int)
# - height (float)
# - is_coach (bool)
# TODO 1.2: Imprime el tipo de cada variable usando type()
# TODO 1.3: Actualiza age sumándole 1 y vuelve a imprimirlo

name = "Emanuel"
age = 28
height = 1.71
is_coach = True

print(f"name type is {type(name)}")
print(f"age type is {type(age)}")
print(f"height type is {type(height)}")
print(f"is_coach  type is {type(is_coach)}")
age = age + 1
print(f"{name}, {age} años, Costa Rica ")

# =========================
# 2) OPERACIONES
# =========================
# TODO 2.1: Crea price = 1.50 y quantity = 10. Calcula total = price * quantity.
# TODO 2.2: Imprime: "The total cost for apples is $X" (con X el total)
# TODO 2.3: Redondea el total a 2 decimales y vuelve a imprimir

price = 1.50
quantity = 10
total_price = price * quantity
print(f"The total price for apples is ${total_price}")

# =========================
# 3) INPUT (conversión)
# =========================
# TODO 3.1: Pide al usuario su nombre (input) y salúdalo
# TODO 3.2: Pide un número y conviértelo a int. Imprime el número + 10
# TIP: int(input("..."))
request_name = str(input(f"Hello what is your name?"))
request_number = int(input(f"Hello, {request_name} can you give me a number"))
print(request_number + 10)
    


# =========================
# 4) IF / ELSE (condicionales)
# =========================
# TODO 4.1: Pide una nota (0-100). Si >= 70 imprime "Pass", si no "Fail"
# TODO 4.2: Pide un número. Si es par imprime "Even", si no "Odd"
# TIP: n % 2 == 0

while True:
    nota = int(input("What is your grade?"))
    if 0<= nota <=100:
        break 
    else:
        print("Incorrect grade. Must be between 0 and 100")
if 100>= nota >=90:
    print("Pass with excellence")
elif 70<= nota < 90:
    print("Pass")
else:
    print("Fail")

ask_number = int(input("Give me a number"))
if ask_number % 2 == 0:
    print("Even")
else: print("Odd")

# =========================
# 5) LOOPS - WHILE (control de repetición)
# =========================
# TODO 5.1: Haz un while que imprima los números del 1 al 5
# TODO 5.2: Haz un while que sume números del 1 al 10 y al final imprima la suma
# TODO 5.3 (bonus): Pide al usuario una contraseña hasta que escriba "chess"

num = 5
while num <= 1:
    print(num)
    num = num + 1

# =========================
# 6) LOOPS - FOR
# =========================
# TODO 6.1: Imprime del 1 al 10 usando range
# TODO 6.2: Imprime los números pares del 0 al 20
# TODO 6.3: Dada la lista nums = [3, 10, 4, 7, 2], imprime cada número y su cuadrado

# =========================
# 7) LISTAS (acceder, modificar, len)
# =========================
nums = [3, 10, 4, 7, 2]

# TODO 7.1: Imprime el primer elemento y el último elemento
# TODO 7.2: Cambia el segundo elemento a 99 y muestra la lista
# TODO 7.3: Imprime el largo de la lista con len()
# TODO 7.4: Recorre la lista y calcula la suma total de sus elementos

# =========================
# 8) DICCIONARIOS (keys -> values)
# =========================
grocery_inventory = {
    "Milk": ("Dairy", 3.50, 8),
    "Eggs": ("Dairy", 5.50, 30),
    "Bread": ("Bakery", 2.99, 15),
    "Apples": ("Produce", 1.50, 50),
}

# Cada item tiene: (category, price, stock)

# TODO 8.1: Imprime el tuple de "Eggs"
# TODO 8.2: Extrae category, price, stock de "Eggs" en 3 variables separadas e imprímelas
# TIP: cat, price, stock = grocery_inventory["Eggs"]

# TODO 8.3: Actualiza el precio de "Eggs" a 6.00 manteniendo categoría y stock
# TODO 8.4: Agrega un nuevo producto "Bananas": ("Produce", 1.20, 40)

# TODO 8.5: Si el stock de "Milk" es menor a 10, imprime "Milk is low on stock!"
# TODO 8.6: Recorre el diccionario e imprime:
# "Item: X | Category: Y | Price: Z | Stock: W"

# =========================
# 9) FUNCIONES (lo que te cuesta, pero aquí lo dominamos)
# =========================
# TODO 9.1: Crea una función greet(name) que devuelva "Hello, <name>!"
# TODO 9.2: Crea una función calculate_total_cost(price, quantity) que retorne price * quantity
# TODO 9.3: Llama calculate_total_cost(1.50, 10) y guarda en apples_total_cost
# Luego imprime: "The total cost for apples is $X"

# TODO 9.4: Crea una función is_even(n) que retorne True si es par, False si no
# TODO 9.5: Usa is_even con números del 1 al 10 y cuenta cuántos pares hay

# =========================
# 10) MEZCLA: LISTAS + FUNCIONES
# =========================
# TODO 10.1: Crea una función average(numbers) que retorne el promedio
# Prueba con nums = [3, 10, 4, 7, 2]

# TODO 10.2: Crea una función max_value(numbers) que retorne el mayor (sin usar max() por ahora)

# =========================
# 11) MINI PROYECTO #1: "CASHIER" (cajero básico)
# =========================
# Objetivo: sumar precios de una lista y aplicar descuento si corresponde
cart = [5.50, 12.99, 3.25, 8.40]

# TODO 11.1: Suma el total del carrito
# TODO 11.2: Si el total es mayor o igual a 30, aplica 10% descuento
# TODO 11.3: Imprime el total final con 2 decimales

# =========================
# 12) MINI PROYECTO #2: INVENTORY MANAGER (diccionario real)
# =========================
# Objetivo: vender productos (bajar stock) y calcular total vendido
# Reglas:
# - vender(product, qty)
# - si no hay stock suficiente, imprime un mensaje y no vende
# - si vende, resta stock y suma al total_earned (price * qty)

# TODO 12.1: Crea total_earned = 0 (variable global)
# TODO 12.2: Define la función sell_item(inventory, product, qty) que:
#   - revise si existe el product
#   - revise si hay stock suficiente
#   - actualice el stock
#   - retorne lo ganado en esa venta (price*qty) o 0 si no pudo vender
# TODO 12.3: Simula estas ventas:
# - sell Eggs 5
# - sell Milk 3
# - sell Apples 60 (debería fallar por stock)
# TODO 12.4: Imprime cuánto ganaste total y el inventario final

# =========================
# FIN
# =========================
print("\n✅ Cuando termines, envíame tu archivo (pegado aquí) o screenshots y lo revisamos sección por sección.")


