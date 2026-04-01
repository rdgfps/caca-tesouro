import random

def criarTabuleiro():
    return [["■" for _ in range(5)] for _ in range(5)]

def mostrarTabuleiro(tab):
    print()
    for linha in tab:
        print(" ".join(linha))
    print()

def lerNumero(mensagem):
    while True:
        entrada = input(mensagem)

        if entrada.strip() == "":
            print("você não digitou nada!")
            continue

        try:
            valor = int(entrada)

            if valor < 1 or valor > 5:
                print("digite um número entre 1 e 5!")
                continue

            return valor

        except:
            print("digite apenas números!")

def salvarPontuacao(nome, pontos):
    with open("ranking.txt", "a") as f:
        f.write(f"{nome} - {pontos}\n")

def mostrarRanking():
    try:
        with open("ranking.txt", "r") as f:
            linhas = f.readlines()

        ranking = []

        for linha in linhas:
            partes = linha.strip().split(" - ")
            if len(partes) == 2:
                nome = partes[0]
                pontos = int(partes[1])
                ranking.append((nome, pontos))

        # ordenar do maior para o menor
        ranking.sort(key=lambda x: x[1], reverse=True)

        print("\n--- RANKING ---")
        for i, (nome, pontos) in enumerate(ranking, start=1):
            print(f"{i}º lugar: {nome} - {pontos} pontos")

    except:
        print("nenhum ranking ainda.")

def limparRanking():
    while True:
        confirm = input("tem certeza que deseja limpar o ranking? (s/n) ").lower().strip()

        if confirm == "s":
            with open("ranking.txt", "w") as f:
                pass
            print("ranking limpo!")
            break
        elif confirm == "n":
            print("operação cancelada!")
            break
        else:
            print("digite somente 's' ou 'n' ")

def jogar(modoADM):
    nome = input("digite seu nome: ").strip()

    if nome == "":
        nome = "jogador"

    tab = criarTabuleiro()

    tesouroLinha = random.randint(1, 5)
    tesouroColuna = random.randint(1, 5)

    if modoADM:
        print(f"[MODO ADM] tesouro está em: ({tesouroLinha}, {tesouroColuna})")

    tentativas = 5
    pontos = 100

    while tentativas > 0:
        print(f"tentativas restantes: {tentativas}")
        mostrarTabuleiro(tab)

        linha = lerNumero("linha (1-5): ")
        coluna = lerNumero("coluna (1-5): ")

        if tab[linha-1][coluna-1] == "X":
            print("você já tentou essa posição!")
            continue

        if linha == tesouroLinha and coluna == tesouroColuna:
            print("parabéns! você achou o tesouro!")
            print(f"pontuação: {pontos}")
            salvarPontuacao(nome, pontos)
            return
        else:
            print("errou!")
            tab[linha-1][coluna-1] = "X"
            tentativas -= 1
            pontos -= 20

    print("\nfim de jogo!")
    print(f"o tesouro estava em: ({tesouroLinha}, {tesouroColuna})")
    salvarPontuacao(nome, 0)

modoADM = False

while True:
    print("\n==== MENU ====")
    print("1 - jogar")
    print("2 - ver ranking")
    print("3 - limpar ranking")
    print("4 - ativar/desativar modo adm")
    print("0 - sair")

    opcao = input("escolha: ").strip()

    if opcao == "1":
        jogar(modoADM)

    elif opcao == "2":
        mostrarRanking()

    elif opcao == "3":
        limparRanking()

    elif opcao == "4":
        modoADM = not modoADM
        if modoADM:
            print("modo adm ativado")
        else:
            print("modo adm desativado")

    elif opcao == "0":
        print("saindo...")
        break
    
    else:
        print("opção inválida!")