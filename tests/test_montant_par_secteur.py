import pytest

from enseigne.demo import creer_enseigne_demo
from enseigne.enseigne import Enseigne
from enseigne.statistiques.montant_par_secteur import montant_par_secteur


def test_montant_par_secteur_demo():
    montants = montant_par_secteur(creer_enseigne_demo())
    assert len(montants) == 5
    assert montants["Cyclisme"] == pytest.approx(46602.60)
    assert montants["Montagne"] == pytest.approx(11343.60)


def test_montant_par_secteur_enseigne_vide():
    assert montant_par_secteur(Enseigne("Vide")) == {}