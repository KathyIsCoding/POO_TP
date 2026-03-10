from abc import ABC, abstractmethod
import random 

def distance_aleatoire():
    return random.randint(1, 10)

# NIVEAU I
class I_Personne(ABC):
    @abstractmethod
    def message(self):
        pass

class I_Guerrier(ABC):
    @abstractmethod
    def combattre(self, cible):
        pass

class I_Soigneur(ABC):
    @abstractmethod
    def soigner(self, cible):
        pass

# NIVEAU II
class PersonnageAbs(I_Personne, ABC):
    def __init__(self, nom):
        self.nom = nom
        self.pv = random.randint(0, 100)

    @abstractmethod
    def message(self):
        pass

# NIVEAU III
class Personnage(PersonnageAbs):
    def message(self):
        print(f"[{self.nom}] points de vie = {self.pv}")

# NIVEAU IV
class Guerrier(Personnage, I_Guerrier):
    def __init__(self, nom, attaque):
        super().__init__(nom)
        self.pts_attaque = attaque 

    def combattre(self, cible):
        d = distance_aleatoire()
        if d > 3:
            print(f"{self.nom} est trop loin pour attaquer ({d} m).")
            return
        cible.pv -= self.pts_attaque
        print(f"{self.nom} frappe {cible.nom} pour {self.pts_attaque} dégâts (distance {d}).")
        if random.random() < 0.2:
            self.pv -= 5
            print(f"{self.nom} se blesse lui-même ! -5 points de vie")

    def message(self):
        print(f"Je suis {self.nom}, un guerrier avec {self.points de vie} points de vie et {self.pts_attaque} points d'attaque.")

class Soigneur(Personnage, I_Soigneur):
    def __init__(self, nom, medoc):
        super().__init__(nom)
        self.pts_medoc = medoc

    def soigner(self, cible):
        d = distance_aleatoire()
        if d > 2:
            print(f"{self.nom} ne peut pas soigner {cible.nom} : trop loin ({d} m).")
            return
        cible.pv += self.pts_medoc
        print(f"{self.nom} soigne {cible.nom} de {self.pts_medoc} points de vie (distance {d}).")
        self.pv -= 2
        print(f"{self.nom} s’épuise en soignant ! -2 points de vie")

    def message(self):
        print(f"Je suis {self.nom}, un soigneur avec {self.pv} points de vie et {self.pts_medoc} points de soin.")

class Paladin(Personnage, I_Guerrier, I_Soigneur):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 10 
        self.pts_medoc = 5 
        self.jours_restant = 0

    def combattre(self, cible):
        d = distance_aleatoire()
        if d > 4:
            print(f"{self.nom} est trop loin pour attaquer ({d} m).")
            return
        cible.pv -= self.pts_attaque
        print(f"{self.nom} frappe {cible.nom} pour {self.pts_attaque} dégâts (distance {d}).")

    def soigner(self, cible):
        if self.jours_restant > 0:
            print(f"{self.nom} doit encore attendre {self.jours_restant} jours avant de pouvoir soigner.")
            self.jours_restant -= 1
            return
        d = distance_aleatoire()
        if d > 2:
            print(f"{self.nom} ne peut pas soigner {cible.nom} : trop loin ({d} m).")
            return
        cible.pv += self.pts_medoc
        print(f"{self.nom} soigne {cible.nom} de {self.pts_medoc} points de vie (distance {d}).")
        self.jours_restant = 3
        print(f"{self.nom} devra attendre 3 jours avant de soigner à nouveau.")

    def message(self):
        print(f"Je suis {self.nom}, un paladin avec {self.pv} points de vie, {self.pts_attaque} points d'attaque et {self.pts_medoc} points de soin.")

class Samourai(Personnage, I_Guerrier):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 18   
        self.vitesse = 12 

    def combattre(self, cible):
        d = distance_aleatoire()
        bonus = 0
        if d > 5:
            bonus = 8
        degats = self.pts_attaque + bonus
        cible.pv -= degats
        print(f"{self.nom} attaque {cible.nom} pour {degats} dégâts (distance {d}).")

    def message(self):
        print(f"Je suis {self.nom}, un samouraï agile ({self.pv} points de vie, {self.pts_attaque} points d'attaque et une vitesse de {self.vitesse}).")

class Viking(Personnage, I_Guerrier):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 14  
        self.rage = 20      

    def combattre(self, cible):
        d = distance_aleatoire()
        if d > 4:
            print(f"{self.nom} est trop loin pour attaquer ({d} m).")
            return
        degats = self.pts_attaque + self.rage // 10
        cible.pv -= degats
        print(f"{self.nom} frappe {cible.nom} pour {degats} dégâts (distance {d}).")
        self.pv -= 3
        print(f"{self.nom} subit le contrecoup de son attaque ! -3 points de vie")

    def message(self):
        print(f"Je suis {self.nom}, un viking  avec ({self.pv} points de vie, {self.pts_attaque} points d'attaque, et j'ai la rage à {self.rage}).")
