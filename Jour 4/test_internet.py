# 1. On importe la librairie qu'on vient d'installer
import requests

print("⏳ Tentative de connexion à allsynthe.com...")

# 2. On utilise la fonction .get() de la librairie pour charger une page
# C'est comme si ton script ouvrait un navigateur web
reponse = requests.get("https://allsynthe.com")

# 3. On analyse la réponse
if reponse.status_code == 200:
    print("✅ Succès ! Google a répondu.")
    print("Voici un bout du code HTML reçu :")
    # On affiche les 200 premiers caractères de la page
    print(reponse.text[:200]) 
else:
    print(f"❌ Erreur : Le code retourné est {reponse.status_code}")