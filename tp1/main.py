from personnage import Personnage
import random

def random_personnage() -> Personnage:
    random_pv = random.randint(1, 100)
    random_nom = "Personnage" + str(random.randint(1, 100))
    return Personnage(pv=random_pv, nom=random_nom)

def main():
    p1 = random_personnage()
    print(f"Nom: {p1.nom}")
    print(f"PV: {p1.pv}")
    p1.ajouter_pv(10)
    print(f"PV: {p1.pv}")

    p2 = random_personnage()
    p1.attaquer(p2)

if __name__ == "__main__":
    main()