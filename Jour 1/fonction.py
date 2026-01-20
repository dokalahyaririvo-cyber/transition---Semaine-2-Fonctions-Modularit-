import math
def calculate_circle_area(radius):
    if radius > 0:
        return 2*math.pi*int(radius)
    else:
        return "Radius must be a positive number."
mon_rayon = input("Entrez le rayon du cercle : ")
aire = calculate_circle_area(float(mon_rayon))
print("L'aire du cercle est :", aire)