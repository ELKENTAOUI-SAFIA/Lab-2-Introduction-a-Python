try:
    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))

    print("+ : Addition")
    print("- : Soustraction")
    print("* : Multiplication")
    print("/ : Division")

    operation = input("Choisissez une opération : ")

    if operation == "+":
        resultat = nombre1 + nombre2
    elif operation == "-":
        resultat = nombre1 - nombre2
    elif operation == "*":
        resultat = nombre1 * nombre2
    elif operation == "/":
        if nombre2 == 0:
            print("Erreur : division par zéro.")
            resultat = None
        else:
            resultat = nombre1 / nombre2
    else:
        print("Opérateur invalide.")
        resultat = None

    if resultat is not None:
        print(f"{nombre1} {operation} {nombre2} = {resultat}")

except ValueError:
    print("Veuillez entrer des nombres valides.")