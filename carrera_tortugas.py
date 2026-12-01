import turtle
import random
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
# DIBUJAR LÍNEA DE META
meta = turtle.Turtle()
meta.hideturtle()
meta.penup()
meta.goto(300, -220)
meta.pendown()
meta.left(90)
meta.forward(440)
# FUNCIÓN PARA INICIAR LA CARRERA
def iniciar_carrera():
    ganador = None
    while ganador is None:
      for corredor in tortugas:
           pasos = random.randint(1, 15)
           corredor.forward(pasos)
           if corredor.xcor() >= 300:
              ganador = corredor.pencolor()
              break

print("¡Ganó la tortuga de color:", ganador, "!")
# EJECUTAR LA CARRERA
iniciar_carrera()
turtle.done()