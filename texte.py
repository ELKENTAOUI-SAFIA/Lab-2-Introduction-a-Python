texte = input("Entrez un mot ou une phrase : ")

original = texte

print(f"Texte original : {original}")
print(f"Longueur : {len(original)}")
print(f"Majuscules : {original.upper()}")
print(f"Minuscules : {original.lower()}")
print(f"Inversé : {original[::-1]}")

nettoye = original.replace(" ", "").lower()

if nettoye == nettoye[::-1]:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")