# Programa principal de gestión de mascotas con POO.
# Se importa la clase Mascota desde el archivo mascota.py.

from mascota import Mascota


def solicitar_mascota(numero):
    """Solicita los datos necesarios para crear una mascota."""
    print(f"\n--- Registro de la mascota {numero} ---")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie (perro, gato, etc.): ")

    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Ingrese la edad utilizando un número entero.")

    # Se crea y devuelve un objeto de la clase Mascota.
    return Mascota(nombre, especie, edad)


if __name__ == "__main__":
    # Creación de al menos dos objetos de la clase Mascota.
    mascota1 = solicitar_mascota(1)
    mascota2 = solicitar_mascota(2)

    # Ejecución de los métodos de cada objeto.
    print("\n========== DATOS REGISTRADOS ==========")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
