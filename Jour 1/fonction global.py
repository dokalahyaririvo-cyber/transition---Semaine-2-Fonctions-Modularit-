def addition(a, b):
    return a + b
def moyenne(a, b, c):
    return (a + b + c) / 3
def soustraction(a, b):
    return a - b
def est_pair(n):
    return n % 2 == 0
def est_sup_age(age):
    return age >= 18
def afficher_message(message):
    return message
print("l'addition de 5 et 3 est:", addition(5, 3))
print("la moyenne de 4, 6 et 8 est:", moyenne(4, 6, 8))
print("la soustraction de 10 et 4 est:", soustraction(10, 4))
print("est 7 un nombre pair?:", est_pair(7))
print("est 8 un nombre pair?:", est_pair(8))
print("est 20 un age superieur ou egal a 18?:", est_sup_age(20))
print("est 16 un age superieur ou egal a 18?:", est_sup_age(16))
print(afficher_message("Bonjour tout le monde!"))