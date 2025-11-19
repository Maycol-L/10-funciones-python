def invertir(cadena):
    if len(cadena) <= 1:
        return cadena
    return cadena[-1] + invertir(cadena[:-1]) 

def es_palindromo(cadena):
    cadena = cadena.replace(" ", "").lower()
    return cadena == invertir(cadena)
    

cadena = input ("ingrese su palabra :")
invertida = invertir(cadena)
print (invertida)

print(es_palindromo(cadena))