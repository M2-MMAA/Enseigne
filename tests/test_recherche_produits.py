from enseigne.demo import creer_enseigne_demo
from enseigne.recherche_produits import rechercher_produits


def test_recherche_sans_tenir_compte_des_majuscules_demo():
    enseigne = creer_enseigne_demo()
    assert len(rechercher_produits(enseigne, "vtt")) == 4
    assert len(rechercher_produits(enseigne, "VTT")) == 4


def test_recherche_sans_resultat():
    enseigne = creer_enseigne_demo()
    assert rechercher_produits(enseigne, "zzz") == []
