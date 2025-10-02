def kaprekar(numero):

    numero_str = str(numero).zfill(4)


    if len(set(numero_str)) == 1:
        print("Error: el número no puede tener los 4 dígitos iguales.")
        return

    contador = 0


    while numero != 6174:
 
        ascendente = int("".join(sorted(numero_str)))
        descendente = int("".join(sorted(numero_str, reverse=True)))
        numero = descendente - ascendente

        numero_str = str(numero).zfill(4)
        contador += 1

        print(f"Iteración {contador}: {descendente} - {ascendente} = {numero}")

        if numero == 6174:
            print(f"\nSe alcanzó el número de Kaprekar (6174) en {contador} iteraciones.")
            break
try:
    numero = int(input("Introduce un número de 4 dígitos: "))

    if 0 <= numero <= 9999:
        kaprekar(numero)
    else:
        print("Por favor, ingresa un número de 4 dígitos válido (0000 - 9999).")

except ValueError:
    print("Error: debes ingresar un número entero.")
