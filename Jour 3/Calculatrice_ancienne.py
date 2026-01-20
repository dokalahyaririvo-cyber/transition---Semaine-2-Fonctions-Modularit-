def demande_float(message : str) -> float:
    while True :
        valeur_str = input(message)
        try : 
            valeur = float(valeur_str)
            return valeur
        except ValueError :
            print("Merci d'entrer un nombre valide")

a = demande_float("Entrez le premier nombre : ")
b = demande_float("Entrez le deuxième nombre : ")

try : 
    print(f"{a} / {b} = {a/b}")
except ZeroDivisionError :
    print("Erreur : Division par zéro impossible.")