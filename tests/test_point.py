from point import Point
from pytest import approx

def verif_point(p, nom, x, y):
    assert p._Point__nom == nom
    assert p._Point__x == x
    assert p._Point__y == y
    assert str(p) == f"{nom}({x},{y})"

def test_point_default():
    p1 = Point()
    p2 = Point(3)
    p3 = Point(5,6)
    p4 = Point(7, 8, 'Pt')
    verif_point(p1, 'O', 0, 0)
    verif_point(p2, 'P1', 3, 0)
    verif_point(p3, 'P2', 5, 6)
    verif_point(p4, 'Pt', 7, 8)
    assert Point.distance(p3,p4) == approx(2.828, rel=1e-3)
    p4.translater(2,3)
    verif_point(p4, 'Pt', 9, 11)
    assert Point.distance(p3,p4) == approx(6.403, rel=1e-3)
