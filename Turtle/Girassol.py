

import turtle

# Configuração da tela
tela = turtle.Screen()
tela.title("Girassol com Python")
tela.bgcolor("lightblue")

# Criando a tartaruga
flor = turtle.Turtle()
flor.speed(0)
flor.pensize(2)

# Função para desenhar uma pétala
def petala():
    flor.color("orange", "yellow")
    flor.begin_fill()

    for i in range(2):
        flor.circle(100, 60)
        flor.left(120)

    flor.end_fill()

# Desenhando 18 pétalas
flor.penup()
flor.goto(0, 80)
flor.pendown()

for i in range(18):
    petala()
    flor.left(20)

# Centro do girassol
flor.penup()
flor.goto(0, 80)
flor.dot(85, "saddlebrown")

# Caule
flor.goto(0, 35)
flor.setheading(270)
flor.pensize(12)
flor.pencolor("forestgreen")
flor.pendown()
flor.forward(250)

# Folha
flor.pensize(2)
flor.color("darkgreen", "green")
flor.penup()
flor.goto(0, -100)
flor.setheading(140)
flor.pendown()

flor.begin_fill()
for i in range(2):
    flor.circle(65, 70)
    flor.left(110)
flor.end_fill()

# Finalização
flor.hideturtle()
tela.mainloop()
