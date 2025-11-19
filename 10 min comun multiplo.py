def mcd(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def mcm(a, b):
    return abs(a * b) // mcd(a, b)

a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))

print("El MCD es:", mcd(a, b))
print("El MCM es:", mcm(a, b))