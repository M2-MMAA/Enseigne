"""Tests de l'enseigne de démonstration."""

from __future__ import annotations

from datetime import date, datetime
from typing import List, Tuple
from urllib.parse import urlparse

import pytest

from enseigne.achat import Achat
from enseigne.demo import creer_enseigne_demo
from enseigne.enseigne import Enseigne
from enseigne.secteur_activite import SecteurActivite
from enseigne.vendeur import Vendeur


@pytest.fixture
def demo() -> Enseigne:
    """L'enseigne de démonstration, avec la graine par défaut.

    Returns:
        L'enseigne.
    """
    return creer_enseigne_demo()


def _secteurs(enseigne: Enseigne) -> List[SecteurActivite]:
    return [secteur for magasin in enseigne.magasins for secteur in magasin.secteurs]


def _vendeurs(enseigne: Enseigne) -> List[Vendeur]:
    return [vendeur for secteur in _secteurs(enseigne) for vendeur in secteur.vendeurs]


def _achats(enseigne: Enseigne) -> List[Achat]:
    return [achat for client in enseigne.clients for achat in client.achats]


def _resume_achats(enseigne: Enseigne) -> List[List[Tuple[str, int, datetime]]]:
    """Résume les achats de chaque client par des valeurs comparables d'une enseigne à l'autre.

    Args:
        enseigne: Enseigne à résumer.

    Returns:
        Pour chaque client, le code du produit, la quantité et la date de ses achats.
    """
    return [
        [(achat.produit.code, achat.quantite, achat.date) for achat in client.achats]
        for client in enseigne.clients
    ]


def test_meme_graine_meme_enseigne(demo: Enseigne) -> None:
    """Deux appels avec la même graine donnent les mêmes achats et les mêmes ventes.

    Ce test couvre aussi l'absence d'horloge : les deux enseignes sont construites à des
    instants différents, et une date lue sur l'horloge les distinguerait.
    """
    autre = creer_enseigne_demo(2026)
    assert _resume_achats(demo) == _resume_achats(autre)
    assert [v.montant_ventes for v in _vendeurs(demo)] == [
        v.montant_ventes for v in _vendeurs(autre)
    ]


def test_graines_differentes_achats_differents() -> None:
    assert _resume_achats(creer_enseigne_demo(1)) != _resume_achats(creer_enseigne_demo(2))


def test_structure_des_magasins(demo: Enseigne) -> None:
    assert len(demo.magasins) == 3
    for magasin in demo.magasins:
        assert len(magasin.secteurs) == 3
    for secteur in _secteurs(demo):
        assert 2 <= len(secteur.rayons) <= 3
        for rayon in secteur.rayons:
            assert 3 <= len(rayon.produits) <= 5


def test_chaque_rayon_a_un_vendeur_de_son_secteur(demo: Enseigne) -> None:
    """Un vendeur par rayon, et des noms de famille tous différents pour les retrouver par nom."""
    for secteur in _secteurs(demo):
        for rayon in secteur.rayons:
            assert rayon.vendeur is not None
        assert [rayon.vendeur for rayon in secteur.rayons] == secteur.vendeurs
    noms = [vendeur.nom for vendeur in _vendeurs(demo)]
    assert len(noms) == 21
    assert len(set(noms)) == len(noms)


def test_chaque_responsable_est_un_vendeur_du_secteur(demo: Enseigne) -> None:
    for secteur in _secteurs(demo):
        assert secteur.responsable is not None
        assert secteur.responsable in secteur.vendeurs


def test_nombres_de_clients_et_d_achats(demo: Enseigne) -> None:
    achats = _achats(demo)
    assert 20 <= len(demo.clients) <= 30
    assert 300 <= len(achats) <= 500
    assert all(1 <= achat.quantite <= 3 for achat in achats)


def test_urls_des_sites_valides(demo: Enseigne) -> None:
    for magasin in demo.magasins:
        decoupage = urlparse(magasin.site_internet.url)
        assert decoupage.scheme == "https"
        assert decoupage.hostname


def test_ventes_des_vendeurs_egales_aux_achats(demo: Enseigne) -> None:
    total_ventes = sum(vendeur.montant_ventes for vendeur in _vendeurs(demo))
    total_achats = sum(achat.montant() for achat in _achats(demo))
    assert total_ventes == pytest.approx(total_achats)


def test_chaque_vendeur_credite_des_achats_de_son_rayon(demo: Enseigne) -> None:
    achats = _achats(demo)
    for vendeur in _vendeurs(demo):
        attendu = sum(a.montant() for a in achats if a.produit.rayon is vendeur.rayon)
        assert vendeur.montant_ventes == pytest.approx(attendu)


def test_dates_des_achats_dans_la_periode(demo: Enseigne) -> None:
    for achat in _achats(demo):
        assert date(2026, 1, 1) <= achat.date.date() <= date(2026, 11, 15)
