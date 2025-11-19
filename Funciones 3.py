def es_primo(n):
    if n < 2:
        return False
    from math import sqrt
    limite = int(sqrt(n))

    for i in range(2, limite + 1):
        if n % i == 0:
            return False
    return True

n = int(input("Ingresa un número: "))
print(es_primo(n))