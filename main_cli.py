from controllers.gestor_metas import GestorMetas
import utils.validaciones as val

def mostrar_menu():
    print("\n" + "="*45)
    print("         MI META - GESTOR DE AHORROS")
    print("="*45)
    print("1. Registrar nuevo objetivo")
    print("2. Mostrar listado de objetivos")
    print("3. Buscar objetivo por nombre")
    print("4. Registrar un ahorro")
    print("5. Ver estado detallado de un objetivo")
    print("6. Modificar un objetivo")
    print("7. Eliminar un objetivo")
    print("8. Resumen general")
    print("0. Salir")
    print("="*45)

def main():
    gestor = GestorMetas()
    
    while True:
        mostrar_menu()
        opcion = val.pedir_entero("Seleccione una opción: ")

        if opcion == 1:
            print("\n--- NUEVO OBJETIVO ---")
            nombre = val.pedir_cadena("Nombre o descripción: ")
            destino = val.pedir_cadena("Destino o motivo: ")
            monto = val.pedir_flotante_positivo("Monto a alcanzar: $")
            gestor.nuevo_objetivo(nombre, destino, monto)
            print("¡Objetivo guardado!")

        elif opcion == 2:
            print("\n--- LISTADO DE OBJETIVOS ---")
            if not gestor.objetivos:
                print("No hay objetivos registrados.")
            for obj in gestor.objetivos.values():
                print(f"[{obj.id_obj}] {obj.nombre} - Meta: ${obj.monto_total}")

        elif opcion == 3: # REQUISITO 11: Buscar
            print("\n--- BUSCAR OBJETIVO ---")
            texto = val.pedir_cadena("Ingrese parte del nombre a buscar: ")
            resultados = gestor.buscar_objetivos(texto)
            if resultados:
                for obj in resultados:
                    print(f"[{obj.id_obj}] {obj.nombre} - Destino: {obj.destino}")
            else:
                print("No se encontraron coincidencias.")

        elif opcion == 4:
            print("\n--- REGISTRAR AHORRO ---")
            id_obj = val.pedir_entero("ID del objetivo: ")
            if id_obj in gestor.objetivos:
                monto = val.pedir_flotante_positivo("Monto a aportar: $")
                gestor.registrar_ahorro(id_obj, monto)
                print("¡Ahorro registrado!")
            else:
                print("Error: ID no encontrado.")

        elif opcion == 5: # REQUISITOS 6, 7, 8, 9, 10: Detalle
            print("\n--- ESTADO DETALLADO ---")
            id_obj = val.pedir_entero("ID del objetivo: ")
            if id_obj in gestor.objetivos:
                obj = gestor.objetivos[id_obj]
                print(f"\nOBJETIVO: {obj.nombre.upper()}")
                print(f"Destino: {obj.destino} | Meta total: ${obj.monto_total}")
                print("-" * 30)
                print("HISTORIAL DE AHORROS:")
                if not obj.ahorros:
                    print("  No hay ahorros registrados.")
                else:
                    for ah in obj.ahorros:
                        print(f"  > Fecha: {ah.fecha} | Monto: ${ah.monto}")
                
                print("-" * 30)
                print(f"Total ahorrado:   ${obj.total_ahorrado():.2f}")
                print(f"Monto faltante:   ${obj.monto_faltante():.2f}")
                print(f"Avance:           {obj.porcentaje_avance():.2f}%")
                print(f"Meta alcanzada:   {'SÍ 🎉' if obj.meta_alcanzada() else 'NO'}")
                print(f"Mayor ahorro:     ${obj.mayor_ahorro():.2f}")
                print(f"Promedio ahorros: ${obj.promedio_ahorros():.2f}")
            else:
                print("Error: ID no encontrado.")

        elif opcion == 6: # REQUISITO 12: Modificar
            print("\n--- MODIFICAR OBJETIVO ---")
            id_obj = val.pedir_entero("ID del objetivo a modificar: ")
            if id_obj in gestor.objetivos:
                obj = gestor.objetivos[id_obj]
                print("(Presione Enter sin escribir para dejar el valor actual)")
                
                n_nom = input(f"Nombre actual ({obj.nombre}): ").strip()
                n_dest = input(f"Destino actual ({obj.destino}): ").strip()
                n_monto = input(f"Monto actual (${obj.monto_total}): ").strip()
                
                # Mantiene el original si el usuario no ingresó nada
                nom_final = n_nom if n_nom else obj.nombre
                dest_final = n_dest if n_dest else obj.destino
                
                # Validación especial para el monto modificado
                while n_monto:
                    try:
                        monto_final = float(n_monto)
                        if monto_final <= 0:
                            raise ValueError
                        break
                    except ValueError:
                        print("Error: Ingrese un monto numérico mayor a cero.")
                        n_monto = input(f"Monto actual (${obj.monto_total}): ").strip()
                
                monto_final = float(n_monto) if n_monto else obj.monto_total
                
                gestor.modificar_objetivo(id_obj, nom_final, dest_final, monto_final)
                print("¡Objetivo modificado!")
            else:
                print("Error: ID no encontrado.")

        elif opcion == 7: # REQUISITO 13: Eliminar
            print("\n--- ELIMINAR OBJETIVO ---")
            id_obj = val.pedir_entero("ID del objetivo a eliminar: ")
            if id_obj in gestor.objetivos:
                confirmar = val.pedir_cadena("¿Seguro que desea eliminar? (S/N): ").lower()
                if confirmar == 's':
                    gestor.eliminar_objetivo(id_obj)
                    print("¡Objetivo y sus ahorros eliminados del sistema!")
                else:
                    print("Operación cancelada.")
            else:
                print("Error: ID no encontrado.")

        elif opcion == 8: # REQUISITO 14: Resumen
            print("\n--- RESUMEN GENERAL ---")
            t_obj, alcanzados, t_ahorrado, m_avance = gestor.resumen_general()
            print(f"Total de objetivos:         {t_obj}")
            print(f"Objetivos alcanzados:       {alcanzados}")
            print(f"Monto total ahorrado:       ${t_ahorrado:.2f}")
            print(f"Objetivo con mayor avance:  {m_avance}")

        elif opcion == 0:
            print("\nGuardando cambios... ¡Gracias por usar Mi Meta!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()