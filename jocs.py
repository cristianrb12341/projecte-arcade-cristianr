import random
import robot

def janken():
    print("1. El primer que arribi a 3 victòries")
    print("2. Al millor de 5 rondes")
    mode = input("Tria mode (1 o 2): ")

    maquina_robot = robot.robot()
    punts_usuari = 0
    punts_robot = 0
    rondes = 0

    while True:
        if mode == "1" and (punts_usuari == 3 or punts_robot == 3):
            break
        if mode == "2" and rondes == 5:
            break

        usuari = input("Tria (pedra, paper, tisora): ")
        maquina = maquina_robot.playing()
        print("El robot ha triat:", maquina)

        if usuari == maquina:
            print("Empat")
        elif usuari == "pedra" and maquina == "tisora":
            print("Guanyes la ronda")
            punts_usuari = punts_usuari + 1
        elif usuari == "paper" and maquina == "pedra":
            print("Guanyes la ronda")
            punts_usuari = punts_usuari + 1
        elif usuari == "tisora" and maquina == "paper":
            print("Guanyes la ronda")
            punts_usuari = punts_usuari + 1
        else:
            print("Guanya el robot")
            punts_robot = punts_robot + 1


        rondes = rondes + 1

    if punts_usuari > punts_robot:
        print("Has guanyat la partida")
    else:
        print("El robot guanya la partida...")

def nana():
    secret = random.randint(1, 100)
    intents = 0
    num = 0

    while num != secret:
        num = int(input("Número (1-100): "))
        intents += 1
        if num < secret:
            print("Massa baix")
        elif num > secret:
            print("Massa alt")

    print("Endevinat en", intents, "intents")