N1 = int(input("Introduce el primer numero"))
N2 = int(input("Introduce el segundo numero"))
N3 = int(input("Introduce el tercero numero"))

if N1 > N2 and N1 > N3:
    print("El nuermo mayor es:",N1)
elif N2 > N1 and N2 > N3:
    print("El nuermo mayor es:",N2)
elif N3 > N1 and N3 > N2:
    print("El nuermo mayor es:",N3)
else:
    print("Los número son iguales")