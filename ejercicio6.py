def validar_ip(ip):
    if ip.startswith(".") or ip.endswith("."):
        print("La dirección IP no puede comenzar ni terminar con un punto.")
    
    bloques = ip.split(".")
    if len(bloques) != 4:
        print("La dirección IP debe contener 4 bloques.")

    for bloque in bloques:
        if len(bloque) == 0:
            print("La dirección IP no puede tener bloques vacíos.")

        if len(bloque) > 3:
            print("Cada bloque de la dirección IP debe tener 3 dígitos como máximo.")

        if not bloque.isdigit():
            print("Cada bloque de la dirección IP debe contener solo números.")

        if bloque != "0" and bloque.startswith("0"):
            print("No puede haber ceros a la izquierda en los bloques, excepto en el bloque '0'.")

        if not (0 <= int(bloque) <= 255):
            print("Cada bloque de la dirección IP debe estar entre 0 y 255.")

    return "La dirección IP es válida."



ip = input("Introduce una dirección IP: ")
print(validar_ip(ip))

