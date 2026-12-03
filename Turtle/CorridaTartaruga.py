import turtle
import random

# Configurando a janela
tela = turtle.Screen()
tela.title("Corrida de Tartarugas")
tela.bgcolor("honeydew")
tela.setup(width=800, height=500)

# Configurações das competidoras
cores = ["red", "blue", "green", "yellow"]
posicoes = [112.5, 37.5, -37.5, -112.5]

nomes_cores = {
    "red": "Vermelha",
    "blue": "Azul",
    "green": "Verde",
    "yellow": "Amarela"
}

# Criando a pista
pista = turtle.Turtle()
pista.hideturtle()
pista.speed(0)
pista.pensize(3)

# Linha de largada
pista.penup()
pista.goto(-300, 150)
pista.pendown()
pista.goto(-300, -150)

# Divisões da pista
pista.pensize(1)

for y in range(-150, 151, 75):
    pista.penup()
    pista.goto(-300, y)
    pista.pendown()
    pista.goto(300, y)

# Linha de chegada quadriculada
for linha in range(30):
    for coluna in range(2):
        pista.penup()
        pista.goto(290 + coluna * 10, 150 - linha * 10)

        if (linha + coluna) % 2 == 0:
            pista.color("black")
        else:
            pista.color("white")

        pista.begin_fill()

        for lado in range(4):
            pista.forward(10)
            pista.right(90)

        pista.end_fill()

# Identificação da pista
pista.color("black")
pista.penup()
pista.goto(-300, -175)
pista.write("LARGADA", align="center",
            font=("Arial", 10, "bold"))

pista.goto(300, -175)
pista.write("CHEGADA", align="center",
            font=("Arial", 10, "bold"))

# Título do jogo
pista.goto(0, 215)
pista.write("CORRIDA DE TARTARUGAS",
            align="center",
            font=("Arial", 22, "bold"))

# Criando as competidoras
tartarugas = []

for i in range(4):
    competidora = turtle.Turtle()
    competidora.shape("turtle")
    competidora.color(cores[i])
    competidora.penup()
    competidora.goto(-300, posicoes[i])

    tartarugas.append(competidora)

# Objeto responsável pelas mensagens
mensagem = turtle.Turtle()
mensagem.hideturtle()
mensagem.penup()


# Função principal do jogo
def jogar():

    mensagem.clear()

    # Retornando à largada
    for i in range(4):
        tartarugas[i].goto(-300, posicoes[i])

    # Escolha do jogador
    aposta = tela.textinput(
        "Faça sua aposta",
        "Vermelha, Azul, Verde ou Amarela?"
    )

    # Validando a escolha
    while True:

        if aposta is None:
            return False

        aposta = aposta.strip().lower()

        if aposta in ["vermelha", "azul",
                      "verde", "amarela"]:
            break

        aposta = tela.textinput(
            "Escolha inválida",
            "Digite uma cor válida:"
        )

    # Iniciando a corrida
    corrida_ativa = True

    while corrida_ativa:
        for competidora in tartarugas:

            distancia = random.randint(1, 10)
            competidora.forward(distancia)

            if competidora.xcor() >= 300:
                vencedora = competidora.pencolor()
                corrida_ativa = False
                break

    # Identificando a vencedora
    nome_vencedora = nomes_cores[vencedora]

    mensagem.color("black")
    mensagem.goto(0, 175)

    mensagem.write(
        f"A tartaruga {nome_vencedora} venceu!",
        align="center",
        font=("Arial", 18, "bold")
    )

    # Verificando a aposta
    mensagem.goto(0, -210)

    if aposta == nome_vencedora.lower():
        mensagem.color("green")
        mensagem.write(
            "Parabéns! Você acertou!",
            align="center",
            font=("Arial", 18, "bold")
        )
    else:
        mensagem.color("red")
        mensagem.write(
            "Você errou! Tente novamente.",
            align="center",
            font=("Arial", 18, "bold")
        )

    # Jogar novamente
    resposta = tela.textinput(
        "Fim da corrida",
        "Deseja jogar novamente? (S/N)"
    )

    if resposta is not None:
        return resposta.strip().lower() == "s"

    return False


# Executando o jogo
while jogar():
    pass

turtle.done()