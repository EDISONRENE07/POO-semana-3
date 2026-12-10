# Programa de gestión de mascotas usando programación tradicional.
# Se utilizan variables y funciones, sin definir clases.

def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota."""
    print("\n--- Registro de mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (perro, gato, etc.): ")

    # Validar que la edad ingresada sea un número entero no negativo.
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Ingrese la edad utilizando un número entero.")

    # Se devuelven los tres datos para utilizarlos en otra función.
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de manera organizada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} año(s)")


# Inicio del programa.
if __name__ == "__main__":
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)
