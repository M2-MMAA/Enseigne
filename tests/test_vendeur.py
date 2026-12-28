"""Tests des ventes d'un vendeur."""

from __future__ import annotations

import pytest


def test_montant_total_sans_vente(graphe):
    assert graphe.jean.montant_total() == 0.0


def test_ajouter_vente_cumule_les_montants(graphe):
    graphe.jean.ajouter_vente(5000)
    graphe.jean.ajouter_vente(3.8)
    assert graphe.jean.montant_total() == pytest.approx(5003.8)
