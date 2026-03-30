import random

def criarTabuleiro():
    return [["-" for _ in range(5)] for _ in range(5)]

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

            if valor < 0 or valor > 4:
                print("digite um número entre 0 e 4!")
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
            print("\n--- RANKING ---")
            print(f.read())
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

    tesouroLinha = random.randint(0, 4)
    tesouroColuna = random.randint(0, 4)

    if modoADM:
        print(f"[MODO ADM] tesouro está em: ({tesouroLinha}, {tesouroColuna})")

    tentativas = 5
    pontos = 100

    while tentativas > 0:
        print(f"tentativas restantes: {tentativas}")
        mostrarTabuleiro(tab)

        linha = lerNumero("linha (0-4): ")
        coluna = lerNumero("coluna (0-4): ")

        if tab[linha][coluna] == "X":
            print("você já tentou essa posição!")
            continue

        if linha == tesouroLinha and coluna == tesouroColuna:
            print("parabéns! você achou o tesouro!")
            print(f"pontuação: {pontos}")
            salvarPontuacao(nome, pontos)
            return
        else:
            print("errou!")
            tab[linha][coluna] = "X"
            tentativas -= 1
            pontos -= 20

    print("\nfim de jogo!")
    print(f"o tesouro estava em: ({tesouroLinha}, {tesouroColuna})")
    salvarPontuacao(nome, 0)

modoADM = False

# MENU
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