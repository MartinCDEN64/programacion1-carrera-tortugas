import turtle
import random
import time

# CONFIGURACIÓN DE LA PANTALLA
pantalla = turtle.Screen()
pantalla.title("Carrera de Tortugas")
pantalla.bgcolor("lightyellow")
pantalla.setup(width=900, height=500)

# CREAR LAS TORTUGAS
colores = ["red", "blue", "green", "purple"]
tortugas = []

for i in range(4):
    corredor = turtle.Turtle()
    corredor.shape("turtle")
    corredor.color(colores[i])
    corredor.penup()
    corredor.goto(-350, 150 - i * 100)
    tortugas.append(corredor)

# Esta tortuga solo sirve para escribir textos en la ventana
escritor = turtle.Turtle()
escritor.hideturtle()
escritor.penup()


# RETO 1: pedir el color de la tortuga que va a ganar
def pedir_apuesta():
    apuesta = ""
    # Se repite hasta que el color sea uno de los cuatro corredores
    while apuesta not in colores:
        apuesta = pantalla.textinput("Apuesta", "¿Qué tortuga ganará? (Realiza una buena elección)")
        if apuesta == None:
            apuesta = ""
        apuesta = apuesta.lower()
    return apuesta


# RETO 2: cuenta regresiva antes de empezar
def cuenta_regresiva():
    escritor.color("black")
    for numero in [3, 2, 1]:
        escritor.clear()
        escritor.goto(0, -20)
        escritor.write(numero, align="center", font=("Arial", 50, "bold"))
        time.sleep(1)
    escritor.clear()
    escritor.goto(0, -20)
    escritor.write("¡COMIENZA LA CARRERA!", align="center", font=("Arial", 30, "bold"))
    time.sleep(1)
    escritor.clear()


# FUNCIÓN PARA INICIAR LA CARRERA
def iniciar_carrera():
    ganador = None
    while ganador is None:
        for corredor in tortugas:
            pasos = random.randint(1, 15)

            # RETO 3: velocidad especial (20 % de probabilidad)
            suerte = random.randint(1, 100)
            if suerte <= 20:
                pasos = pasos + 20
                print("¡Impulso para la tortuga", corredor.pencolor(), "!")

            corredor.forward(pasos)
            if corredor.xcor() >= 300:
                ganador = corredor.pencolor()
                break
    print("¡Ganó la tortuga de color:", ganador, "!")
    return ganador


# RETO 4 y RETO 1: mostrar el ganador y si acertó, dentro de la ventana
def mostrar_resultado(ganador, apuesta):
    escritor.color(ganador)
    escritor.goto(0, 20)
    escritor.write("¡Ganó la tortuga " + ganador + "!", align="center", font=("Arial", 26, "bold"))

    escritor.color("black")
    escritor.goto(0, -30)
    if apuesta == ganador:
        escritor.write("¡Acertaste!", align="center", font=("Arial", 20, "bold"))
        print("¡Acertaste!")
    else:
        escritor.write("Perdiste, tu apuesta fue " + apuesta, align="center", font=("Arial", 20, "bold"))
        print("Perdiste, tu apuesta fue", apuesta)


# RETO 5: poner las tortugas otra vez en la salida
def reiniciar_posiciones():
    for i in range(4):
        tortugas[i].goto(-350, 150 - i * 100)
    escritor.clear()

# RETO 6: dibujar el escenario (título, carriles, salida y meta)
def dibujar_escenario():
    lapiz = turtle.Turtle()
    lapiz.hideturtle()
    lapiz.speed(0)
    lapiz.penup()

    # Título dentro de la pantalla
    lapiz.goto(0, 215)
    lapiz.write("CARRERA DE TORTUGAS", align="center", font=("Arial", 18, "bold"))

    # Carriles: 5 líneas horizontales
    lapiz.pensize(1)
    lapiz.color("gray")
    y = 200
    for i in range(5):
        lapiz.penup()
        lapiz.goto(-350, y)
        lapiz.pendown()
        lapiz.goto(300, y)
        y = y - 100

    # Línea de salida
    lapiz.penup()
    lapiz.goto(-350, -200)
    lapiz.pencolor("black")
    lapiz.pensize(4)
    lapiz.pendown()
    lapiz.goto(-350, 200)
    lapiz.penup()
    lapiz.goto(-350, 205)
    lapiz.write("SALIDA", align="center", font=("Arial", 10, "bold"))

    # Línea de meta (más gruesa y roja)
    lapiz.goto(300, -200)
    lapiz.pencolor("red")
    lapiz.pensize(6)
    lapiz.pendown()
    lapiz.goto(300, 200)
    lapiz.penup()
    lapiz.goto(300, 205)
    lapiz.write("META", align="center", font=("Arial", 10, "bold"))


# PROGRAMA PRINCIPAL
dibujar_escenario()

jugar_otra_vez = "si"
while jugar_otra_vez == "si":
    reiniciar_posiciones()
    apuesta = pedir_apuesta()
    cuenta_regresiva()
    ganador = iniciar_carrera()
    mostrar_resultado(ganador, apuesta)

    # RETO 5: preguntar si quiere volver a jugar
    jugar_otra_vez = pantalla.textinput("Reiniciar", "¿Quieres jugar otra vez? (si / no)")
    if jugar_otra_vez == None:
        jugar_otra_vez = "no"
    jugar_otra_vez = jugar_otra_vez.lower()

turtle.done()

