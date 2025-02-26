from personnage import Personnage
import random

def random_personnage() -> Personnage:
    random_pv = random.randint(1, 100)
    random_nom = "Personnage" + str(random.randint(1, 100))
    return Personnage(pv=random_pv, nom=random_nom)

def main():
    p = random_personnage()
    print(p)
    p.ajouter_pv(10)
    print(p)
    p.se_reposer()
    print(p)

if __name__ == "__main__":
    main()
