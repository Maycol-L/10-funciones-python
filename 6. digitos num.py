def digitos(dig):
    dig = abs(dig)
    contador = 0
    if dig == 0:
        return 1
    while dig > 0:
        dig //=  10
        contador += 1
    return contador 
num = int(input("ingrese su numero :"))
digito = digitos(num)
print(f"su numero tiene {digito} digitos")