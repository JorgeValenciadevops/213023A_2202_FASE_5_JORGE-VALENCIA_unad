import random
import tkinter as tk
from tkinter import messagebox


class ObjetoJuego:
    """Clase base para los objetos del juego."""

    def __init__(self, nombre):
        self.nombre = nombre
    # herencia polimorfica, cada clase hija implementa su propia forma de mostrar información
    def mostrar_informacion(self):
        """Cada clase hija define su propia forma de mostrar información."""
        pass


class Contraseña(ObjetoJuego):
    """Clase encargada de generar y validar contraseñas."""

    def __init__(self):
        super().__init__("Contraseña")
        self.mayusculas = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
        self.minusculas = "abcdefghijklmnñopqrstuvwxyz"
        self.numeros = "0123456789"
        self.caracteres_especiales = "¿¡?=)(/¨*+-%&$#!"
        self.caracteres_permitidos = (
            self.mayusculas + self.minusculas + self.numeros + self.caracteres_especiales
        )

    def mostrar_informacion(self):
        print(f"{self.nombre}: esta clase genera y valida contraseñas.")

    def generar_contraseña(self, longitud):
        """Genera una contraseña aleatoria válida y sin caracteres repetidos."""
        if not isinstance(longitud, int):
            raise TypeError("La longitud debe ser un número entero.")

        if longitud < 8:
            raise ValueError("La longitud mínima permitida es 8 caracteres.")

        if longitud > len(self.caracteres_permitidos):
            raise ValueError("La longitud solicitada es demasiado grande.")

        contraseña = []

        contraseña.append(random.choice(self.mayusculas))
        contraseña.append(random.choice(self.minusculas))
        contraseña.append(random.choice(self.numeros))
        contraseña.append(random.choice(self.caracteres_especiales))

        caracteres_disponibles = list(self.caracteres_permitidos)
        for caracter in contraseña:
            if caracter in caracteres_disponibles:
                caracteres_disponibles.remove(caracter)

        while len(contraseña) < longitud:
            caracter = random.choice(caracteres_disponibles)
            contraseña.append(caracter)
            caracteres_disponibles.remove(caracter)

        random.shuffle(contraseña)
        return "".join(contraseña)

    def validar_contraseña(self, contraseña):
        """Retorna True si la contraseña cumple con todos los requisitos."""
        if not isinstance(contraseña, str):
            return False

        if len(contraseña) < 8:
            return False

        if len(set(contraseña)) != len(contraseña):
            return False

        if not any(caracter in self.mayusculas for caracter in contraseña):
            return False

        if not any(caracter in self.minusculas for caracter in contraseña):
            return False

        if not any(caracter in self.numeros for caracter in contraseña):
            return False

        if not any(caracter in self.caracteres_especiales for caracter in contraseña):
            return False

        return True


class Cofre(ObjetoJuego):
    """Representa el cofre que se abre según la calidad de la contraseña."""

    def __init__(self, tipo, puntos):
        super().__init__("Cofre")
        self.tipo = tipo
        self.puntos = puntos

    def mostrar_informacion(self):
        """Cada cofre tiene un tipo y una cantidad de puntos asociados."""
        print(f"{self.nombre}: {self.tipo}")
        print(f"Puntos obtenidos: {self.puntos}")

    @classmethod
    def crear_cofre(cls, contraseña):
        """Asigna un cofre positivo si la contraseña es válida y maldito si no."""
        generador = Contraseña()
        if not generador.validar_contraseña(contraseña):
            return cls("Maldito", -20)

        if len(contraseña) >= 20 and any(caracter in generador.caracteres_especiales for caracter in contraseña):
            return cls("Legendario", 50)
        if len(contraseña) >= 15:
            return cls("Raro", 25)
        return cls("Común", 10)


class JuegoCazador:
    """Administra el puntaje y el nombre del jugador."""

    def __init__(self):
        self.puntaje = 0
        self.generador = Contraseña()
        self.nombre_jugador = ""

    def validar_nombre(self, nombre):
        """Valida que el nombre del jugador solo tenga letras."""
        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if not nombre.isalpha():
            raise ValueError("El nombre solo debe contener letras.")
        return nombre.title()


def iniciar_interfaz():
    """Crea la interfaz gráfica para generar contraseñas y ver el resultado."""
    juego = JuegoCazador()

    ventana = tk.Tk()
    ventana.title("Cazador de Contraseñas")
    ventana.geometry("420x600")
    ventana.resizable(False, False)

    tk.Label(ventana, text="Ingrese su nombre", font=("Arial", 14)).pack(pady=(20, 5))

    entrada_nombre = tk.Entry(ventana, width=30, font=("Arial", 12))
    entrada_nombre.pack(pady=5)

    tk.Label(ventana, text="Ingrese la longitud de la contraseña", font=("Arial", 12)).pack(pady=(10, 5))

    entrada_longitud = tk.Entry(ventana, width=20, font=("Arial", 12))
    entrada_longitud.pack(pady=5)

    def ingresar():
        try:
            nombre = juego.validar_nombre(entrada_nombre.get())
            juego.nombre_jugador = nombre

            longitud_texto = entrada_longitud.get().strip()
            if not longitud_texto:
                raise ValueError("Debe ingresar la longitud.")

            longitud = int(longitud_texto)
            if longitud < 8:
                raise ValueError("La longitud mínima debe ser 8.")

            contraseña = juego.generador.generar_contraseña(longitud)
            cofre = Cofre.crear_cofre(contraseña)
            juego.puntaje += cofre.puntos

            mensaje = (
                f"Jugador: {juego.nombre_jugador}\n"
                f"Contraseña: {contraseña}\n"
                f"Cofre: {cofre.tipo}\n"
                f"Puntos: {cofre.puntos}\n"
                f"Puntaje total: {juego.puntaje}"
            )
            area_texto.delete("1.0", tk.END)
            area_texto.insert(tk.END, mensaje)
            messagebox.showinfo("Contraseña generada", f"Contraseña: {contraseña}\nCofre: {cofre.tipo}")
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    tk.Button(ventana, text="Ingresar", width=20, command=ingresar).pack(pady=10)

    tk.Label(ventana, text="Datos del juego", font=("Arial", 12, "bold")).pack(pady=(10, 5))

    area_texto = tk.Text(ventana, width=40, height=8, font=("Arial", 11))
    area_texto.pack(padx=10, pady=5)
    area_texto.insert(tk.END, "Aún no hay datos del juego.\nIngrese su nombre para comenzar.")

    def salir():
        ventana.destroy()

    tk.Button(ventana, text="Salir", width=20, command=salir).pack(pady=10)

    ventana.mainloop()


if __name__ == "__main__":
    iniciar_interfaz()
