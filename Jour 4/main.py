# main.py
import outils # <--- C'est ici que la magie opère

print("--- Démarrage du programme ---")

# 1. On utilise une fonction du module 'outils'
nom_utilisateur = "Stagiaire"
message = outils.get_message_bienvenue(nom_utilisateur)
print(message)

# 2. On en utilise une autre
prix_achat = 50.0
taxe = outils.calcul_tva(prix_achat)
print(f"La TVA sur {prix_achat}€ est de {taxe}€")