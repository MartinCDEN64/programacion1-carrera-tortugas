import turtle
import random

# CONFIGURAR LA PANTALLA
pantalla = turtle.Screen()
pantalla.title("🐢 Atrapa la comida")
pantalla.bgcolor("black")
pantalla.setup(width=700, height=600)

# CREAR EL JUGADOR
jugador = turtle.Turtle()
jugador.shape("turtle")
jugador.color("lime")
jugador.penup()
jugador.speed(0)

# CREAR LA COMIDA
comida = turtle.Turtle()
comida.shape("circle")
comida.color("red")
comida.penup()
comida.speed(0)
comida.goto(100, 100)

# CREAR MARCADOR
puntos = 0

marcador = turtle.Turtle()
marcador.hideturtle()
marcador.color("white")
marcador.penup()
marcador.goto(0, 250)

def mostrar_puntos():
    marcador.clear()
    marcador.write(
        "Puntos: " + str(puntos),
        align="center",
        font=("Arial", 20, "bold")
    )

# FUNCIONES DE MOVIMIENTO
def arriba():
    jugador.setheading(90)
    jugador.forward(20)
    verificar_comida()

def abajo():
    jugador.setheading(270)
    jugador.forward(20)
    verificar_comida()

def izquierda():
    jugador.setheading(180)
    jugador.forward(20)
    verificar_comida()

def derecha():
    jugador.setheading(0)
    jugador.forward(20)
    verificar_comida()

# DETECTAR SI ATRAPA LA COMIDA
def verificar_comida():
    global puntos

    if jugador.distance(comida) < 25:

        puntos += 1
        mostrar_puntos()

        x = random.randint(-300, 300)
        y = random.randint(-220, 220)

        comida.goto(x, y)

        print("¡Comida atrapada!")
        print("Puntos:", puntos)

# CONFIGURAR TECLADO
pantalla.listen()
pantalla.onkey(arriba, "Up")
pantalla.onkey(abajo, "Down")
pantalla.onkey(izquierda, "Left")
pantalla.onkey(derecha, "Right")

# MOSTRAR PUNTOS INICIALES
mostrar_puntos()

# INICIAR JUEGO
pantalla.mainloop()