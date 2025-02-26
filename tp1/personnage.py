class Personnage:
    def __init__(self, pv, nom):
        self.__pv = pv
        self.nom = nom
    
    @property
    def pv(self):
        return self.__pv
    
    def ajouter_pv(self, pv: int):
        self.__pv += pv
    
    def attaquer(self, ennemi):
        pass