def super_convertisseur(*montants_euro, **options):
    """
    *montants_euro (args) : Un ou plusieurs montants à convertir (Tuple).
    **options (kwargs) : Options comme 'taux' ou 'devise' (Dictionnaire).
    """
    # 1. Récupération des options depuis **kwargs
    # .get() permet de définir une valeur par défaut si l'option n'est pas donnée
    taux = options.get('taux', 1.091)      # Défaut : 1.091
    devise = options.get('devise', 'USD')  # Défaut : USD
    
    print(f"--- Conversion vers {devise} (Taux: {taux}) ---")
    
    resultats = []
    
    # 2. Traitement de la liste variable *args
    for m in montants_euro:
        converti = m * taux
        print(f"{m} €  -> {converti:.2f} {devise}")
        resultats.append(converti)
        
    return resultats

# --- EXEMPLES D'UTILISATION ---

print("\n1. Cas simple (comme ton code actuel) :")
super_convertisseur(100, 300) 
# args=(100, 300), kwargs={} (vides, donc valeurs par défaut utilisées)

print("\n2. Cas multiple avec *args :")
super_convertisseur(10, 20, 50, 200) 
# args=(10, 20, 50, 200), kwargs={}

print("\n3. Cas complet avec args ET kwargs :")
super_convertisseur(100, 200, taux=0.85, devise="GBP")
# args=(100, 200), kwargs={'taux': 0.85, 'devise': 'GBP'}