from tp1.personnage import Personnage

def test_ajouter_pv():
    pv_initial = 10
    pv_ajout = 5
    p = Personnage(pv=pv_initial, nom="Personnage")
    p.ajouter_pv(pv_ajout)
    assert p.pv == pv_initial + pv_ajout
    
def test_attaquer():
    p1 = Personnage(pv=10, nom="Personnage1")
    initial_pv_p2 = 10
    p2 = Personnage(pv=initial_pv_p2, nom="Personnage2")
    p1.attaquer(p2)
    assert p2.pv < initial_pv_p2

