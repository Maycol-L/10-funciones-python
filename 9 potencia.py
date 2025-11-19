def potencia(base, exponente):
    resultado = 1
    for _ in range(exponente):
        resultado *= base
    return resultado

base = int(input("ingrese la base :"))
exponente = int(input("ingrese el exponente :"))
total = potencia(base, exponente)
print("es igual a", total)