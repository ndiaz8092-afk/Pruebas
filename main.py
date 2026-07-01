tareas = []

while True:
    print("\n===== GESTOR DE TAREAS =====")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Eliminar tarea")
    print("4. Marcar tarea como completada")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        tarea = input("Ingrese la tarea: ")
        tareas.append(tarea)
        print("Tarea agregada correctamente.")

    elif opcion == "2":
        if len(tareas) == 0:
            print("No hay tareas registradas.")
        else:
            print("\nLista de tareas:")
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")

    elif opcion == "3":
        if len(tareas) == 0:
            print("No hay tareas para eliminar.")
        else:
            print("\nLista de tareas:")
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")

            numero = int(input("Ingrese el número de la tarea a eliminar: "))

            if 1 <= numero <= len(tareas):
                tareas.pop(numero - 1)
                print("Tarea eliminada correctamente.")
            else:
                print("Número inválido.")

    elif opcion == "4":
        if len(tareas) == 0:
            print("No hay tareas registradas.")
        else:
            print("\nLista de tareas:")
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")

            numero = int(input("Número de tarea completada: "))

            if 1 <= numero <= len(tareas):
                tareas[numero - 1] = tareas[numero - 1] + " ✔️"
                print("Tarea marcada como completada.")
            else:
                print("Número inválido.")

    elif opcion == "5":
        print("Hasta luego.")
        break

    else:
        print("Opción no válida.")
