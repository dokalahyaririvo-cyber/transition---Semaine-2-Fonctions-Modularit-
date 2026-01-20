# outils.py
import random

def get_message_bienvenue(nom: str) -> str:
    """Renvoie un message de bienvenue aléatoire."""
    messages = [
        f"Salut {nom}, prêt à coder ?",
        f"Bienvenue {nom} dans le monde de Python !",
        f"Hello {nom}, ton environnement fonctionne à merveille."
    ]
    return random.choice(messages)

def calcul_tva(prix: float) -> float:
    return prix * 0.20

if __name__ == "__main__":
    # Test rapide des fonctions du module
    print(get_message_bienvenue("Testeur"))
    print(f"TVA sur 100€ : {calcul_tva(100)}€")