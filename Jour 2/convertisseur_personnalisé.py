# convertir un montant en devise soit existant soit par défaut
def euro_to_devise(montant_euro : float, taux : float = 1.091) -> float : 
    return montant_euro * taux

print("====Entrer un montant en euro à convertir====")
montant_str = input("Entrer la montant en euro que vous voulez convertir : ")
montant = float(montant_str)

choix_taux = input("Voulez-vous entrer un taux de conversion personnalisé ? (o/n) : ")
if choix_taux.lower() == 'o' :
    taux_str = input("Entrer le taux de conversion personnalisé : ")
    taux = float(taux_str)
    montant_convertir = euro_to_devise(montant, taux)
    devise_choisi = input("Entrer le nom de la devise choisie : ")
    print(f"Le montant converti est : {montant_convertir:.2f} en {devise_choisi}.")
else:
    montant_convertir = euro_to_devise(montant)
    print(f"Le montant converti est : {montant_convertir:.2f} dans la devise choisie.")
