# calculer le preix TTC d'un produit
def calculate_prix_ttc(prix_ht, taux_tva):
    multiplicateur = 1 + taux_tva / 100
    return prix_ht*multiplicateur

print("=====Prix du produit hors tax======")
prix_ht = float(input("Entrer le prix HT du produit: "))
taux_tva = float(input("Entrer le taux de TVA (%): ")) 
prix_ttc = calculate_prix_ttc(prix_ht, taux_tva)
print("Le prix TTC du produit est:", round(prix_ttc, 2), "euros")
