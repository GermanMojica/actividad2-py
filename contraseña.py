
contraseña_escrita = input("Digita la contraseña: ")

palabras_separadas = contraseña_escrita.split(" ")

contraseña_almacenada = "German123"

if contraseña_almacenada == contraseña_escrita:
    print("Iniciando sesion...")
else:
    print("Contraseña equivocada, intende de nuevo")