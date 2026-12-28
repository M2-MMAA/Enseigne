"""Tests du montant total d'un secteur d'activité."""

from __future__ import annotations

import pytest

from enseigne.rayon import Rayon
from enseigne.secteur_activite import SecteurActivite


def test_montant_total_secteur_vide():
    assert SecteurActivite("Natation").montant_total() == 0.0


def test_montant_total_somme_des_rayons(graphe):
    graphe.jean.ajouter_vente(100)
    graphe.paul.ajouter_vente(25.5)
    graphe.secteur.ajouter_rayon(Rayon("Squash"))  # sans vendeur : compte pour 0
    assert graphe.secteur.montant_total() == pytest.approx(125.5)
