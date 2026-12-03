from controllers.cliente_controller import ClienteController
from controllers.producto_controller import ProductoController
from controllers.orden_controller import OrdenController
from controllers.materia_prima_controller import MateriaPrimaController
from controllers.maquina_controller import MaquinaController
from controllers.empleado_controller import EmpleadoController
from controllers.asignacion_produccion_controller import AsignacionProduccionController


def main():
    controladores = {
        "1": ("Clientes", ClienteController()),
        "2": ("Productos", ProductoController()),
        "3": ("Órdenes de Producción", OrdenController()),
        "4": ("Materias Primas", MateriaPrimaController()),
        "5": ("Máquinas", MaquinaController()),
        "6": ("Empleados", EmpleadoController()),
        "7": ("Asignaciones de Producción", AsignacionProduccionController()),
    }

    while True:
        print("\n==========================================")
        print("       TEXTILPRO CRUD (MVC POR TABLA)")
        print("==========================================")
        for clave, (nombre, _) in controladores.items():
            print(f"  {clave}. {nombre}")
        print("  0. Salir")
        print("==========================================")
        opcion = input("Seleccione una tabla: ").strip()

        if opcion == "0":
            print("Saliendo...")
            break
        elif opcion in controladores:
            _, ctrl = controladores[opcion]
            ctrl.ejecutar()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()