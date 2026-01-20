def demander_nombre(message : str) -> int:
    while True : 
        valeur_str = input(message)
        try : 
            valeur = int(valeur_str)
            return valeur
        except ValueError :
            print("Merci d'entrer un nombre entier valide.")
age = demander_nombre("Veuillez entrer votre âge : ")
print("tu as", age, "ans")