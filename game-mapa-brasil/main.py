import turtle
import pandas as pd

# == CONFIGURAÇÃO DA TELA ===  

screen = turtle.Screen()
screen.title("Jogo do Mapa do Brasil")
screen.setup(width=800, height=600)
image = "brasil_mapa.gif"
screen.addshape(image)
turtle.shape(image)

# == LENDO O CSV COM OS ESTADOS === 
data_estado = pd.read_csv("brasil_lista.csv")
todos_estados = data_estado["state"].tolist()

estado_lower = [estado.lower() for estado in todos_estados]

advinhou_estado = []

t_estado = turtle.Turtle()
t_estado.hideturtle()
t_estado.penup()

# Turtle que escreve o placar em uma “caixa” fixa
placar_turtle = turtle.Turtle()
placar_turtle.hideturtle()
placar_turtle.penup()
placar_turtle.goto(-350, 250)  # posição do placar (canto superior esquerdo)

def atualizar_placar():
    placar_turtle.clear()
    placar_turtle.write(f"Acertos: {len(advinhou_estado)}/27", font=("Arial", 16, "bold"))

# Escreve o placar inicial
atualizar_placar()

while len(advinhou_estado) < 27:

    resposta = screen.textinput(
        title="Adivinhe o Estado",
        prompt="Qual estado é esse? (Escreva 'sair' para encerrar)"
    )

    if not resposta:
        break

    resposta = resposta.strip().lower()

    if resposta == "sair":
        break

    if (resposta in estado_lower and
        resposta not in [s.lower() for s in advinhou_estado]):

        advinhou_estado.append(resposta)

        atualizar_placar()

        #screen.title(f"Adivinhou os Estados do Brasil ({len(advinhou_estado)}/27)")

        row = data_estado[data_estado.state.str.lower() == resposta]

        x, y = row["x"].values[0], row["y"].values[0]

        t_estado.goto(x, y)
        t_estado.write(row["state"].values[0])

df_advinhou = pd.DataFrame(advinhou_estado, columns=["state"])
df_advinhou.to_csv("brasil_adivinhados.csv", index=False)

estado_nao_adivinhados = [estado for estado in todos_estados if estado.lower() not in advinhou_estado]
df_perdidos = pd.DataFrame(estado_nao_adivinhados, columns=["Estado_Não_Advinhado"])
df_perdidos.to_csv("brasil_perdidos.csv", index=False)


turtle.mainloop()