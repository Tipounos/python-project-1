from random import shuffle

val_cartes = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "valet": 10,
    "dame": 10,
    "roi": 10,
    "as": 1
}

signes_cartes = [
    "pique",
    "coeur",
    "trefle",
    "carreaux"
]

liste_cartes = []

def generer_cartes():
    for valeur in val_cartes:
        for signe in signes_cartes:
            liste_cartes.append((valeur, signe))    

    return liste_cartes

def melanger_cartes(cartes):
    shuffle(cartes)
    return cartes

liste_cartes = generer_cartes()
liste_cartes = melanger_cartes(liste_cartes)

print(liste_cartes)