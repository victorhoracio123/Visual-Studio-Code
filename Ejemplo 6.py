for i in range(5):
    print(f"Iteracion {i}")

suma_pares = 0

for numero in range(2, 21, 2):
    if(numero % 2) == 0:
        suma_pares +=numero 

print("La suma de los numeros pares es:", suma_pares)