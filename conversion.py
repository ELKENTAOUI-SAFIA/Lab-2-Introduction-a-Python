print("1. Celsius vers Fahrenheit et Kelvin")
print("2. Fahrenheit vers Celsius")

choix = input("Choisissez une conversion : ")

try:
    if choix == "1":
        c = float(input("Entrez la température en Celsius : "))

        f = c * 9 / 5 + 32
        k = c + 273.15

        print(f"{c}°C = {f}°F = {k}K")

    elif choix == "2":
        f = float(input("Entrez la température en Fahrenheit : "))

        c = (f - 32) * 5 / 9

        print(f"{f}°F = {c}°C")

    else:
        print("Choix invalide.")

except ValueError:
    print("Veuillez entrer une valeur numérique.")