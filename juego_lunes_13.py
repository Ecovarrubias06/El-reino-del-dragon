#Eduardo Covarrubias Martinez
#ID:00605127
#Tecnologias de la informacion y negocios digitales

import random

def jugar():
    print(" Bienvenido al Reino del Dragón \n")

    nombre = input("Ingresa tu nombre: ")
    puntos = 0
    seguir = True

    while seguir:
        print("\nHay 3 caminos frente a ti...")
        print("1) Camino 1")
        print("2) Camino 2")
        print("3) Camino 3")

        eleccion = input("Elige un camino (1, 2 o 3): ")

        while eleccion not in ["1", "2", "3"]:
            eleccion = input("Elige correctamente (1, 2 o 3): ")

        print("\nAvanzando por el camino... ")

        # Generar cuevas (cada ejecución cambia)
        # Siempre habrá 1 amable y 1 hambriento
        cuevas = ["amable", "hambriento"]
        random.shuffle(cuevas)

        cueva1 = cuevas[0]
        cueva2 = cuevas[1]

        # Elegir aleatoriamente en qué cueva cae el jugador
        cueva_elegida = random.choice([cueva1, cueva2])

        print("\nTe encuentras con una cueva... 😰")

        if cueva_elegida == "amable":
            print(f" ¡{nombre}, encontraste un dragón AMABLE!")
            print("Te regaló su tesoro ")
            puntos += 100
            print(f"Puntos actuales: {puntos}")
        else:
            print(f"¡{nombre}, te encontraste un dragón HAMBRIENTO!")
            print("Te comió... fin del juego")
            print(f"Puntos perdidos: {puntos}")
            puntos = 0
            break

        # Preguntar si quiere seguir
        continuar = input("\n¿Quieres seguir jugando? (si/no): ").lower()
        if continuar != "si":
            seguir = False

    # Mensaje final
    if puntos > 0:
        print(f"\n ¡Felicidades {nombre}! Terminaste con {puntos} puntos.")
    else:
        print(f"\n {nombre}, suerte para la próxima.")

    # Reiniciar juego
    reiniciar = input("\n¿Quieres reiniciar el juego? (si/no): ").lower()
    if reiniciar == "si":
        jugar()
    else:
        print(" Gracias por jugar")

# Ejecutar
jugar()
