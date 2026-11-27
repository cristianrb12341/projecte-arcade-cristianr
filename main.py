import jocs

while True:
    print("\nBENVINGUT/DA AL MINI ARCADE")
    print("1. Jugar a Pedra, Paper, Tisora")
    print("2. Jugar a Endevinar el Número")
    print("S. Sortir")

    opcio = input("Tria una opció: ")

    if opcio == "1":
        jocs.janken()
    elif opcio == "2":
        jocs.nana()
    elif opcio == "S" or opcio == "s":
        print("Fins aviat!")
        break
    else:
        print("Opció incorrecta")

