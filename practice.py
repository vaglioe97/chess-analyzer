# =========================
# 5) LOOPS - WHILE (control de repetición)
# =========================
# TODO 5.1: Haz un while que imprima los números del 1 al 5
# TODO 5.2: Haz un while que sume números del 1 al 10 y al final imprima la suma
# TODO 5.3 (bonus): Pide al usuario una contraseña hasta que escriba "chess"

num = 1
while num <= 5:
    print(num)
    num = num + 1
  
    
total = 0
num = 1
while num <=10:
    total = total + num
    num = num +1
    print(total)
      

password = ""


while password != "chess":
    input("Insert password: ")

    if password != "chess":
        print("Incorrect")
    
print("Correct")