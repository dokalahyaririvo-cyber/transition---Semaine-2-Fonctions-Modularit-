
def inscription(age):
    age = int(input("Veuillez entrer votre âge : "))
    if age < 18:
        # On déclenche l'alarme manuellement
        raise ValueError("Accès refusé : Vous devez être majeur.")
    else : 
        print("Inscription validée !")

inscription(20)