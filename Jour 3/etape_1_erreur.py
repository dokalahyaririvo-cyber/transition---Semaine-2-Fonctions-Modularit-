print("====Démo erreurs====")
try : 
    print(10/0)
except ZeroDivisionError as e:
    print("Une erreur est survenue :", e)
    e.add_note("Vous avez tenté de diviser par zéro, ce qui n'est pas permis.")
    raise  # On relance l'erreur avec sa note collée dessus
finally:
    print("===Fin de la démo===")


try :
    val=int("abc")
except ValueError as e:
    print("Une erreur est survenue :", e)
    e.add_note("Vous avez tenté de convertir une chaîne non numérique en entier.")
    raise  # On relance l'erreur avec sa note collée dessus