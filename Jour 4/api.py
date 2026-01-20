import requests

url = "https://api.chucknorris.io/jokes/search?query={query}"
reponse = requests.get(url)

# .json() transforme la réponse en dictionnaire Python utilisable
donnees = reponse.json() 

print("🤠 Blagues disponibles :")
print(donnees) # On affiche la liste des catégories de blagues