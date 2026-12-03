
import turtle

# Configuração da tela
tela = turtle.Screen()
tela.title("Pétalas do Girassol")
tela.bgcolor("white")

# Criando a tartaruga
flor = turtle.Turtle()
flor.speed(5)
flor.pensize(2)

# Função para desenhar uma pétala
def petala():
    flor.color("orange", "gold")
    flor.begin_fill()

    for i in range(2):
        flor.circle(120, 45)
        flor.left(135)

    flor.end_fill()

# Desenhando 18 pétalas
for i in range(18):
    petala()
    flor.left(20)

# Finalização
flor.hideturtle()
tela.mainloop()
