def menu_opciones():
    print("-- Aplicación CUD TareasPendientes --")
    print("1. Adicionar Tarea")
    print("2. Consultar Tarea")
    print("3. Actualizar Tarea")
    print("4. Eliminar Tarea")
    print("5. Salir")
    opcion = int(input("Ingrese una opción: "))
    return opcion

def AdicionarTarea(tareas):
    descripcion = input("Ingresa la descripción de la tarea: ")
    estado = input("Ingresa el estado de la tarea (por ejemplo: Pendiente, En progreso, Completada): ")
    tiempo = input("Ingresa el tiempo de la tarea en MINUTOS (por ejemplo: 50): ")
    nueva_clave = str(len(tareas)+1).zfill(2)
    tareas[nueva_clave] = {"descripcion": descripcion, "estado" : estado, "tiempo": tiempo}
    print(f"Tarea #{nueva_clave} ha sido agregada con exito.")

def ConsultarTarea(tareas):
    for clave, tarea_info in tareas.items():
        print(f"Tarea ID {clave}: {tarea_info['descripcion']} - Estado: {tarea_info['estado']} - Tiempo: {tarea_info['tiempo']} minutos")


def ActualizarTarea(tareas):
    actu = input("Digite el numero de la tarea a actualizar: ")
    if actu in tareas:
        descripcion = input("Ingresa la descripción de la tarea: ")
        estado = input("Ingresa el estado de la tarea (por ejemplo: Pendiente, En progreso, Completada): ")
        tiempo = input("Ingresa el tiempo de la tarea en MINUTOS (por ejemplo: 50): ")
        tareas[actu] = {"descripcion": descripcion, "estado" : estado, "tiempo": tiempo}
        print(f"Tarea #{actu} ha sido actualizada con éxtio.")
    else:
        print("Tarea no encontrada.")

def EliminarTarea(tareas):
    elim = input("Digite el numero de la tarea a eliminar: ")
    if elim in tareas:
        del tareas[elim]
        print("Tarea eliminada correctamente.")
    else:
        print("Tarea no encontrada.")

def tareaDic():
    tareas = {
    "01": {"descripcion": "Levantamiento de requisitos", "estado": "Pendiente", "tiempo": 60},
    "02": {"descripcion": "Programación citas medicas", "estado": "Pendiente", "tiempo": 180},
    "03": {"descripcion": "CRUD de clientes", "estado": "Pendiente", "tiempo": 50}
} 
    return tareas

def main():
    tareas = tareaDic()
    while True:
        try:
            opcion = menu_opciones()
            if opcion == 1:
                AdicionarTarea(tareas)
            elif opcion == 2:
                ConsultarTarea(tareas)
            elif opcion == 3:
                ActualizarTarea(tareas)
            elif opcion == 4:
                EliminarTarea(tareas)
            elif opcion == 5:
                print("FIN DEL PROGRAMA.")
                break
            else :
                print("Opción no valida")
        except ValueError:
            print("Digite un numero entero.")
        
main()