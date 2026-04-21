from abc import ABC, abstractmethod
import random

# INTERFACES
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

# CLASSE ABSTRAITE
class PersonnageAbs(I_Personne, ABC):
    def __init__(self, nom):
        self._nom = nom
        self._pv = random.randint(50, 100)

    @property
    def nom(self):
        return self._nom

    @property
    def pv(self):
        return self._pv

    def ajouter_pv(self, val):
        self._pv += val

    @abstractmethod
    def message(self):
        pass

# CLASSE DE BASE
class Personnage(PersonnageAbs):
    def message(self):
        print(f"{self.nom} a {self.pv} PV")

    def __str__(self):
        classe = type(self).__name__
        txt = f"{classe} : {self.nom} ({self.pv} PV)"

        if isinstance(self, I_Guerrier):
            txt += f", attaque={self.pts_attaque}"

        if isinstance(self, I_Soigneur):
            txt += f", soin={self.pts_medoc}"

        if isinstance(self, Samourai):
            txt += f", vitesse={self.vitesse}"

        if isinstance(self, Viking):
            txt += f", rage={self.rage}"

        return txt

# CLASSES CONCRÈTES

class Guerrier(Personnage, I_Guerrier):
    def __init__(self, nom, attaque):
        super().__init__(nom)
        self.pts_attaque = attaque

    def combattre(self, cible):
        cible.ajouter_pv(-self.pts_attaque)

class Soigneur(Personnage, I_Soigneur):
    def __init__(self, nom, medoc):
        super().__init__(nom)
        self.pts_medoc = medoc

    def soigner(self, cible):
        cible.ajouter_pv(self.pts_medoc)

class Paladin(Personnage, I_Guerrier, I_Soigneur):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 10
        self.pts_medoc = 5

    def combattre(self, cible):
        cible.ajouter_pv(-self.pts_attaque)

    def soigner(self, cible):
        cible.ajouter_pv(self.pts_medoc)

class Samourai(Personnage, I_Guerrier):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 18
        self.vitesse = 12

    def combattre(self, cible):
        cible.ajouter_pv(-self.pts_attaque)

class Viking(Personnage, I_Guerrier):
    def __init__(self, nom):
        super().__init__(nom)
        self.pts_attaque = 14
        self.rage = 20

    def combattre(self, cible):
        degats = self.pts_attaque + self.rage // 10
        cible.ajouter_pv(-degats)