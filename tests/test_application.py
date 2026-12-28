"""Tests des recherches par nom et de l'enregistrement d'un achat."""

from __future__ import annotations

from datetime import date

import pytest

from enseigne.application import (
    Montant,
    RechercheError,
    chercher_vendeurs,
    enregistrer_achat,
    montants_rayon,
    montants_secteur,
)
from enseigne.client import Client
from enseigne.magasin import Magasin
from enseigne.produit import Produit
from enseigne.rayon import Rayon
from enseigne.secteur_activite import SecteurActivite
from enseigne.site_internet import SiteInternet
from enseigne.vendeur import Vendeur


@pytest.fixture
def anne(graphe):
    """Ajoute au graphe une vendeuse du même nom que Paul Durand, dans un nouveau rayon.

    Returns:
        La vendeuse.
    """
    rayon = Rayon("Padel")
    anne = Vendeur("Durand", "Anne", "0655667788", "anne.durand@exemple.fr",
                   date(2025, 3, 3), 1, rayon)
    graphe.secteur.ajouter_rayon(rayon)
    graphe.secteur.ajouter_vendeur(anne)
    return anne


@pytest.fixture
def tom(graphe):
    """Ajoute au graphe un client du même nom que Léa Martin.

    Returns:
        Le client.
    """
    tom = Client("Martin", "Tom", "0600000001", "tom.martin@exemple.fr")
    graphe.enseigne.ajouter_client(tom)
    return tom


def test_vendeurs_homonymes(graphe, anne):
    assert chercher_vendeurs(graphe.enseigne, "Durand") == [graphe.paul, anne]
    assert chercher_vendeurs(graphe.enseigne, "Anne Durand") == [anne]


@pytest.mark.parametrize("nom", ["benguigui", "  BENGUIGUI ", "Bénguigui", "jean benguigui"])
def test_vendeur_sans_majuscules_accents_ni_espaces(graphe, nom):
    assert chercher_vendeurs(graphe.enseigne, nom) == [graphe.jean]


@pytest.mark.parametrize("nom", ["Jean", "Bengui", "Martin", ""])
def test_vendeur_introuvable(graphe, nom):
    """Ni le prénom seul, ni un morceau de nom, ni un client ne donnent un vendeur."""
    with pytest.raises(RechercheError):
        chercher_vendeurs(graphe.enseigne, nom)


def test_montants_rayon(graphe):
    graphe.jean.ajouter_vente(150.0)
    assert montants_rayon(graphe.enseigne, " tennis ") == [Montant("Sport Lyon", "Tennis", 150.0)]


def test_montants_secteur(graphe):
    graphe.jean.ajouter_vente(150.0)
    graphe.paul.ajouter_vente(25.0)
    assert montants_secteur(graphe.enseigne, "RAQUETTES") == [
        Montant("Sport Lyon", "Raquettes", 175.0)
    ]


def test_morceau_de_nom_refuse(graphe):
    """« ten » ne trouve pas « Tennis », ni « raq » « Raquettes » : il faut le nom entier."""
    with pytest.raises(RechercheError):
        montants_rayon(graphe.enseigne, "ten")
    with pytest.raises(RechercheError):
        montants_secteur(graphe.enseigne, "raq")


def test_secteur_inconnu_donne_chaque_nom_une_fois(graphe):
    magasin = Magasin("Sport Nantes", "Nantes", SiteInternet("https://www.sport-nantes.fr"))
    magasin.ajouter_secteur(SecteurActivite("Raquettes"))
    magasin.ajouter_secteur(SecteurActivite("Montagne"))
    graphe.enseigne.ajouter_magasin(magasin)
    with pytest.raises(RechercheError) as erreur:
        montants_secteur(graphe.enseigne, "zzz")
    assert str(erreur.value).count("Raquettes") == 1
    assert "Montagne" in str(erreur.value)


def test_enregistrer_achat(graphe):
    avant = graphe.rayon_badminton.montant_total()
    achat = enregistrer_achat(graphe.enseigne, "martin", "p002", 3)
    assert achat.produit is graphe.volant
    assert achat.quantite == 3
    assert graphe.lea.achats == [graphe.achat, achat]
    assert graphe.rayon_badminton.montant_total() == pytest.approx(avant + 37.50)


def test_clients_homonymes(graphe, tom):
    with pytest.raises(RechercheError, match="prénom") as erreur:
        enregistrer_achat(graphe.enseigne, "Martin", "P001", 1)
    assert "Léa Martin" in str(erreur.value)
    assert "Tom Martin" in str(erreur.value)
    assert graphe.lea.achats == [graphe.achat]
    assert tom.achats == []
    achat = enregistrer_achat(graphe.enseigne, "tom martin", "P001", 1)
    assert tom.achats == [achat]


def test_code_porte_par_deux_produits(graphe):
    Produit("P001", "Grip", 5.0, graphe.rayon_badminton)
    with pytest.raises(RechercheError):
        enregistrer_achat(graphe.enseigne, "Martin", "P001", 1)
    assert graphe.lea.achats == [graphe.achat]
