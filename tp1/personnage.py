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

    def __str__(self) -> str:
        return f"nom: {self.__nom}\nPV: {self.__pv}"

    