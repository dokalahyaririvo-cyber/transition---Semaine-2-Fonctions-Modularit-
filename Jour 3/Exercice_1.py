num = 10
div = 0

try:
    # On tente l'opération risquée
    resultat = num / div
    print(f"Le résultat est {resultat}")

except ZeroDivisionError:
    # On gère la crise si ça plante
    print("Impossible de diviser par zéro !")