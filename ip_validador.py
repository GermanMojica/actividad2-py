def validar_ip(ip):
    if " " in ip:
        print("No puede tener espacios en blanco")
        return False
    
    for caracter in ip:
        if not(caracter.isdigit() or caracter == "."):
            return False
    if ip.startswith(".") or ip.endswith("."):
        return False
    
    
    bloques = ip.split(".")
    
    if len(bloques)!= 4:
        return False
    for bloque in bloques:
        
    
    return True



ip_usuario = input("Ingrese Direccion IP a validar: ")
if validar_ip(ip_usuario):
    print("La direccion IP es valida.")
else:
    print("La direccion IP no es valida.")