import random

ARQUIVO_RANKING = "ranking.txt"

def carregar_ranking():
    try:
        with open(ARQUIVO_RANKING, "r") as f:
            linhas = f.readlines()
            ranking = [tuple(linha.strip().split(",")) for linha in linhas]
            # Converte pontuação para inteiro
            ranking = [(nome, int(pontos)) for nome, pontos in ranking]
            return ranking
    except FileNotFoundError:
        return []

def salvar_ranking(ranking):
    with open(ARQUIVO_RANKING, "w") as f:
        for nome, pontos in ranking:
            f.write(f"{nome},{pontos}\n")

def nivel_de_dificuldade():
    print("\nQual o nível de dificuldade?")
    print("1 - Fácil (20 tentativas)")
    print("2 - Médio (10 tentativas)")
    print("3 - Difícil (5 tentativas)")

    try:
        nivel = int(input("Defina o nível: "))
    except ValueError:
        print("⚠️ Entrada inválida. Nível será Difícil por padrão.")
        return 3

    if nivel == 1:
        return 20
    elif nivel == 2:
        return 10
    elif nivel == 3:
        return 5
    else:
        print("⚠️ Nível inválido. Nível será Difícil por padrão.")
        return 3

def jogar():
    print("🎯 Bem-vindo ao jogo de adivinhação!")

    numero_secreto = random.randint(1, 100)
    pontos = 100  
    total_de_tentativas = nivel_de_dificuldade()

    for rodada in range(1, total_de_tentativas + 1):
        print(f"\nTentativa {rodada} de {total_de_tentativas}")
        chute_stat = input("Digite um número entre 1 e 100: ")

        try:
            chute = int(chute_stat)
        except ValueError:
            print("⚠️ Por favor, digite um número válido.")
            continue

        if chute < 1 or chute > 100:
            print("⚠️ Você deve digitar um número entre 1 e 100.")
            continue

        if chute == numero_secreto:
            print(f"🎉 Você acertou! Fez {pontos} pontos.")
            break
        else:
            if chute > numero_secreto:
                print("🔼 Você errou! O chute foi maior que o número secreto.")
            else:
                print("🔽 Você errou! O chute foi menor que o número secreto.")

            pontos_perdidos = abs(numero_secreto - chute)
            pontos -= pontos_perdidos
            pontos = max(pontos, 0)  

            if rodada == total_de_tentativas:
                print(f"\n💀 Fim de jogo! O número secreto era {numero_secreto}.")
                print(f"Você fez {pontos} pontos.")

   
    nome = input("\nDigite seu nome para o ranking: ")
    ranking = carregar_ranking()
    ranking.append((nome, pontos))
    ranking.sort(key=lambda x: x[1], reverse=True)
    salvar_ranking(ranking)

    print("\n🏆 Ranking dos jogadores:")
    for posicao, (jogador, score) in enumerate(ranking, start=1):
        print(f"{posicao}. {jogador} - {score} pontos")


if __name__ == "__main__":
    jogar()