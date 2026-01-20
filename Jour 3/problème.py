try:
    raise ValueError("Erreur de valeur")
except ValueError as e:
    e.add_note("Ceci est arrivé le Lundi matin")
    raise  # On relance l'erreur avec sa note collée dessus
