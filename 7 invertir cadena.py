def invertir(cadena):
    if len(cadena) <= 1:
        return cadena
    return cadena[-1] + invertir(cadena[:-1]) 
cadena = input ("ingrese su palabra :")
invertida = invertir(cadena)
print (invertida)