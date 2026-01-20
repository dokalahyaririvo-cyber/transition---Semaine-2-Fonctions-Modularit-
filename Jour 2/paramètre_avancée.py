def bonjour (prenom : str = "Inconnue") -> str :
    return f"Bonjour, {prenom} !"

bonjour()
print(bonjour("Alice"))
print(bonjour())
