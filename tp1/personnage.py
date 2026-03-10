#En m'inspirant de main.py j'ai ajouté ces classes car elles ont utiliséés dans le fichier
from Q1 import I_Guerrier 
from Q1 import I_Soigneur
from Q1 import Samourai
from Q1 import Viking

class Personnage:
    def __init__(self, pv, nom):
        self.__pv = pv
        self.__nom = nom
    
    @property
    def pv(self):
        return self.__pv
    
    def ajouter_pv(self, pv: int):
        self.__pv += pv
    
    def se_reposer(self):
        pass

    #def __str__(self) -> str:
        #return f"nom: {self.__nom}\nPV: {self.__pv}"
    #Redéfinition de __str__(self) Question 2

    def __str__(self) -> str:
    #Nom de la classe
        classe = type(self).__name__

        #nom + points de vie
        affiche = f"{classe} : {self.nom} a ({self.pv} points de vie)"

        #Si c'est un guerrier afficher attaque
        if isinstance(self, I_Guerrier):
            affiche += f"et points d'attaque = {self.pts_attaque}"

        # Si c'est un soigneur → afficher soin
        if isinstance(self, I_Soigneur):
            affiche += f"et Medoc = {self.pts_medoc}"

        #Cas particuliers (autres guerriers)
        if issubclass(type(self), Samourai):
            affiche += f"et Vitesse = {self.vitesse}"

        if issubclass(type(self), Viking):
            affiche += f"et Rage = {self.rage}"

        return affiche

