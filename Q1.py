from abc import ABC, abstractmethod

import random 

#NIVEAU I: Creer les interfaces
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

#NIVEAU II: Classe abstraite
class PersonnageAbs(I_Personne, ABC):
    def __init__(self, nom):
        self.nom = nom
        self.pv = random.randint(0, 100)
    @abstractmethod
    def message(self):
        pass
    
#NIVEAU III: Classe de base 
class Personnage(PersonnageAbs):
    def message(self):
        print(f"[{self.nom}] points de vie = {self.pv}")    

#NIVEAU IV: Classes mieux définies
class Guerrier(Personnage, I_Guerrier):
    def __init__(self, nom, attaque):
        super().__init__(nom)
        self.pts_attaque = attaque 

    def combattre(self, cible):
        cible.pv -= self.pts_attaque
    
    def message(self):
        print(f"Je suis {self.nom}, un guerrier avec {self.pv} points de vie et {self.pts_attaque} points d'attaque.")

class Soigneur(Personnage, I_Soigneur):
    def __init__(self, nom, medoc):
        super().__init__(nom)
        self.pts_medoc = medoc

    def soigner(self, cible):
        cible.pv += self.pts_medoc

    def message(self):
        print(f"Je suis {self.nom}, un soigneur avec {self.pv} points de vie et {self.pts_soin} points de soin.")

class Paladin(Personnage, I_Guerrier, I_Soigneur):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 10 
        self.pts_medoc = 5 

    def combattre(self, cible):
        cible.pv -= self.pts_attaque

    def soigner(self, cible):
        cible.pv += self.pts_medoc

    def message(self):
        print(f"Je suis {self.nom}, un paladin avec {self.pv} points de vie, {self.pts_attaque} points d'attaque et {self.pts_medoc} points de soin.")

class Samourai(Personnage, I_Guerrier):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 18   
        self.vitesse = 12 

    def combattre(self, cible):
        cible.pv -= self.pts_attaque

    def message(self):
        print(f"Je suis {self.nom}, un samouraï agile ({self.pv} points de vie, {self.pts_attaque} points d'attaque et une vitesse de {self.vitesse}).")

class Viking(Personnage, I_Guerrier):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 14  
        self.rage = 20      

    def combattre(self, cible):
        degats = self.pts_attaque + self.rage // 10
        cible.pv -= degats

    def message(self):
        print(f"Je suis {self.nom}, un viking féroce avec ({self.pv} points de vie, {self.pts_attaque} points d'attaque, et j'ai la rage à {self.rage}).")
