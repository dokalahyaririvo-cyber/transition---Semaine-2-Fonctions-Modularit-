print("Tentative de connexion au serveur...")

try:
    # On simule un bug de connexion
    resultat = 1 / 0 
    print("Connexion réussie !")

except ZeroDivisionError:
    print("Erreur : La connexion a échoué.")

finally:
    # Ce bloc doit s'exécuter DANS TOUS LES CAS (succès ou échec)
    print("--- Déconnexion en cours... ---")