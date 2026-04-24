
# -*- coding: utf-8 -*-
import random
import time
import sys

jogoAtivo = 1

while jogoAtivo == 1:

    print("      Jokenpo     ")

    print("Escolha numero de rodadas: ")
    print("1 - Melhor de 1")
    print("2 - Melhor de 3")
    rodadas = int(input("Escolha o modo de jogo: "))

    while rodadas < 1 or rodadas > 2:
        print("Opcao invalida! Digite apenas 1 ou 2.")
        rodadas = int(input("Escolha o modo de jogo: "))

    print("Escolha modo de jogo: ")
    print("1 - Contra o computador")
    print("2 - Dois jogadores")
    print("3 - Computador contra Computador")
    modo = int(input("Escolha o modo de jogo: "))

    while modo < 1 or modo > 3:
        print("Opcao invalida! Digite apenas 1, 2 ou 3.")
        modo = int(input("Escolha o modo de jogo: "))

    jogar = 1
    vitoriasj1 = 0
    vitoriasj2 = 0

    while jogar == 1:

        if modo == 3:

            jogador1 = random.randint(1, 3)

            escolhaStr = ""

            if jogador1 == 1:
                escolhaStr = "Pedra"

            if jogador1 == 2:
                escolhaStr = "Papel"

            if jogador1 == 3:
                escolhaStr = "Tesoura"

            texto = "Computador 1 escolheu: " + escolhaStr

            i = 0
            while i < len(texto):
                sys.stdout.write(texto[i])
                sys.stdout.flush()
                time.sleep(0.05)
                i = i + 1
            print("")

        else:

            print("1 - Pedra")
            print("2 - Papel")
            print("3 - Tesoura")
            jogador1 = int(input("Jogador 1, escolha sua jogada: "))

            while jogador1 < 1 or jogador1 > 3:
                print("Jogada invalida! Escolha 1, 2 ou 3.")
                jogador1 = int(input("Jogador 1, escolha sua jogada: "))

        if modo == 1 or modo == 3:
            jogador2 = random.randint(1, 3)
        else:
            jogador2 = int(input("Jogador 2, escolha sua jogada: "))
            while jogador2 < 1 or jogador2 > 3:
                print("Jogada invalida! Escolha 1, 2 ou 3.")
                jogador2 = int(input("Jogador 2, escolha sua jogada: "))

        escolha2Str = ""

        if jogador2 == 1:
            escolha2Str = "Pedra"

        if jogador2 == 2:
            escolha2Str = "Papel"

        if jogador2 == 3:
            escolha2Str = "Tesoura"

        if modo == 2:
            texto = "Jogador 2 escolheu: " + escolha2Str
        else:
            texto = "Computador 2 escolheu: " + escolha2Str

        i = 0
        while i < len(texto):
            sys.stdout.write(texto[i])
            sys.stdout.flush()
            time.sleep(0.05)
            i = i + 1
        print("")

        time.sleep(0.5)

        if jogador1 == jogador2:
            texto = "Empate!"
        elif jogador1 == 1 and jogador2 == 3:
            texto = "Jogador 1 venceu a rodada"
            if modo == 3:
                texto = "Computador 1 venceu a rodada"
            vitoriasj1 = vitoriasj1 + 1
        elif jogador1 == 2 and jogador2 == 1:
            texto = "Jogador 1 venceu a rodada"
            if modo == 3:
                texto = "Computador 1 venceu a rodada"
            vitoriasj1 = vitoriasj1 + 1
        elif jogador1 == 3 and jogador2 == 2:
            texto = "Jogador 1 venceu a rodada"
            if modo == 3:
                texto = "Computador 1 venceu a rodada"
            vitoriasj1 = vitoriasj1 + 1
        else:
            texto = "Jogador 2 venceu a rodada"
            if modo == 3:
                texto = "Computador 2 venceu a rodada"
            vitoriasj2 = vitoriasj2 + 1

        i = 0
        while i < len(texto):
            sys.stdout.write(texto[i])
            sys.stdout.flush()
            time.sleep(0.05)
            i = i + 1
        print("")

        texto = "Placar:"
        i = 0
        while i < len(texto):
            sys.stdout.write(texto[i])
            sys.stdout.flush()
            time.sleep(0.05)
            i = i + 1
        print("")

        texto = "Jogador 1: " + str(vitoriasj1)
        i = 0
        while i < len(texto):
            sys.stdout.write(texto[i])
            sys.stdout.flush()
            time.sleep(0.05)
            i = i + 1
        print("")

        texto = "Jogador 2: " + str(vitoriasj2)
        i = 0
        while i < len(texto):
            sys.stdout.write(texto[i])
            sys.stdout.flush()
            time.sleep(0.05)
            i = i + 1
        print("")

        if rodadas == 1:
            jogar = 0
        else:
            if vitoriasj1 == 2 or vitoriasj2 == 2:
                jogar = 0

    texto = "Fim de jogo"
    i = 0
    while i < len(texto):
        sys.stdout.write(texto[i])
        sys.stdout.flush()
        time.sleep(0.05)
        i = i + 1
    print("")

    texto = "Deseja continuar jogando?"
    i = 0
    while i < len(texto):
        sys.stdout.write(texto[i])
        sys.stdout.flush()
        time.sleep(0.05)
        i = i + 1
    print("")

    texto = "1- Sim"
    i = 0
    while i < len(texto):
        sys.stdout.write(texto[i])
        sys.stdout.flush()
        time.sleep(0.05)
        i = i + 1
    print("")

    texto = "2- Nao"
    i = 0
    while i < len(texto):
        sys.stdout.write(texto[i])
        sys.stdout.flush()
        time.sleep(0.05)
        i = i + 1
    print("")

    jogoAtivo = int(input("Digite sua escolha: "))
    while jogoAtivo != 1 and jogoAtivo != 2:
        print("Opcao invalida! Digite apenas 1 ou 2.")
        jogoAtivo = int(input("Escolha se deseja continuar jogando: "))

texto = "Jogo Finalizado"
i = 0
while i < len(texto):
    sys.stdout.write(texto[i])
    sys.stdout.flush()
    time.sleep(0.05)
    i = i + 1
print("")
