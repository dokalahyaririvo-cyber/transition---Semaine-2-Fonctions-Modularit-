from outils import bonjour_utilisateur, calcul_tva

bonjour_utilisateur("Alice")

taxe = calcul_tva(100)

print(f"La TVA sur 100€ est de {taxe}€")