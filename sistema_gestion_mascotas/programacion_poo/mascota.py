# Definición de la clase Mascota.
# La clase representa de manera general a una mascota.

class Mascota:
    def __init__(self, nombre, especie, edad):
        # Atributos: características propias de cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos del objeto de forma organizada."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra un sonido de ejemplo según la especie."""
        especie = self.especie.strip().lower()

        if especie == "perro":
            sonido = "¡Guau, guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        elif especie == "vaca":
            sonido = "¡Muuu!"
        else:
            sonido = "La mascota hace un sonido."

        print(f"{self.nombre} dice: {sonido}")
