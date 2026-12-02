from calcul import ajouter


def test_ajouter_deux_nombres():
    assert ajouter(2, 3) == 5


def test_ajouter_nombre_negatif():
    assert ajouter(-1, 1) == 0
