contraseña = input("Introduce una contraseña: ")

def validar_contraseña(contra):
    if len(contra) < 8:
        print("Tiene que tener al menos 8 caracteres.")

    tiene_mayuscula = False
    for letra in contra:
        if 'A' <= letra <= 'Z':
            tiene_mayuscula = True
            break
    if tiene_mayuscula == False:
        print("Debe tener al menos una mayúscula.")

    tiene_numero = False
    for letra in contra:
        if '0' <= letra <= '9':
            tiene_numero = True
            break
    if tiene_numero == False:
        print("Debe tener al menos un número.")

    caracteres_especial = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
    tiene_caracter = False
    for letra in contra:
        if letra in caracteres_especial:
            tiene_caracter = True
            break
    if tiene_caracter == False:
        print("Debe tener al menos un (@, #, $, %, &, etc.).")

    if len(contra) >= 8 and tiene_mayuscula and tiene_numero and tiene_caracter:
        return "La contraseña es válida."
    else:
        return "La contraseña no cumple los requisitos."

resultado = validar_contraseña(contraseña)
print(resultado)