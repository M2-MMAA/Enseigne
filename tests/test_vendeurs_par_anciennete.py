from enseigne.demo import creer_enseigne_demo
from enseigne.enseigne import Enseigne
from enseigne.statistiques.vendeurs_par_anciennete import vendeurs_par_anciennete


def test_vendeurs_les_plus_anciens_demo():
    vendeurs = vendeurs_par_anciennete(creer_enseigne_demo())
    assert len(vendeurs) == 21
    assert [vendeur.nom for vendeur in vendeurs[:3]] == ["Castagne", "Guichard", "Haddad"]


def test_enseigne_vide():
    assert vendeurs_par_anciennete(Enseigne("Vide")) == []
