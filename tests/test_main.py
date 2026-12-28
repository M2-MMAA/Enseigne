"""Tests de la commande enseigne, sur les données de démonstration (valeurs écrites en dur)."""

from __future__ import annotations

from datetime import date
from typing import Callable, List

import pytest

from enseigne.__main__ import main
from enseigne.rayon import Rayon
from enseigne.vendeur import Vendeur


@pytest.fixture
def lancer(capsys: pytest.CaptureFixture[str]) -> Callable[..., List[str]]:
    """Donne une fonction qui lance une commande sans erreur.

    Returns:
        La fonction : elle prend les arguments de la commande et renvoie les lignes affichées,
        où les suites d'espaces sont réduites à une seule.
    """

    def _lancer(*arguments: str) -> List[str]:
        assert main(arguments) == 0
        sortie = capsys.readouterr()
        assert sortie.err == ""
        return [" ".join(ligne.split()) for ligne in sortie.out.splitlines()]

    return _lancer


def test_accueil(lancer):
    lignes = lancer()
    assert lignes[:7] == [
        "Enseigne Sport+ (données de démonstration)",
        "Magasins : 3",
        "Secteurs : 9",
        "Rayons : 21",
        "Vendeurs : 21",
        "Clients : 24",
        "Achats : 323",
    ]
    aide = "\n".join(lignes[7:])
    for commande in ("vendeurs", "fiche", "montants", "clients", "produits", "achat"):
        assert commande in aide


def test_vendeurs(lancer):
    lignes = lancer("vendeurs")
    assert len(lignes) == 3 + 9 + 21
    assert lignes[:5] == [
        "Sport+ Lyon",
        "Cyclisme",
        "Hugo Valmont (rayon VTT, responsable du secteur) : 7424.10 €",
        "Inès Carlier (rayon Vélo de route) : 14914.30 €",
        "Bastien Rocheval (rayon Accessoires vélo) : 704.40 €",
    ]
    assert sum("responsable" in ligne for ligne in lignes) == 9


@pytest.mark.parametrize("arguments, attendu", [
    (["--rayon", "vtt"], [
        "Sport+ Lyon, VTT : 7424.10 €",
        "Sport+ Grenoble, VTT : 6003.90 €",
        "Total : 13428.00 €",
    ]),
    (["--rayon", "velo de route"], [
        "Sport+ Lyon, Vélo de route : 14914.30 €",
        "Sport+ Grenoble, Vélo de route : 16932.00 €",
        "Total : 31846.30 €",
    ]),
    (["--rayon", "ski"], ["Sport+ Grenoble, Ski : 6973.00 €"]),
    (["--secteur", "cyclisme"], [
        "Sport+ Lyon, Cyclisme : 23042.80 €",
        "Sport+ Grenoble, Cyclisme : 23559.80 €",
        "Total : 46602.60 €",
    ]),
    (["--vendeur", "Pélissier"], ["Florian Pelissier (rayon Accessoires vélo) : 623.90 €"]),
])
def test_montants_choisis(lancer, arguments, attendu):
    assert lancer("montants", *arguments) == attendu


def test_montants(lancer):
    lignes = lancer("montants")
    assert len(lignes) == 3 + 9 + 21 + 1
    assert lignes[:3] == [
        "Sport+ Lyon : 27783.10 €", "Cyclisme : 23042.80 €", "VTT : 7424.10 €",
    ]
    assert "Sport+ Grenoble : 40690.40 €" in lignes
    assert "Sport+ Nantes : 6814.70 €" in lignes
    assert lignes[-1] == "Total : 75288.20 €"


@pytest.mark.parametrize("nom", ["valmont", "Hugo Valmont"])
def test_fiche(lancer, nom):
    assert lancer("fiche", nom) == [
        "Vendeur : Hugo Valmont",
        "- Tél : 0639980101",
        "- Mail : hugo.valmont@exemple.fr",
        "- Montant des ventes : 7424.10 €",
    ]


def test_vendeurs_homonymes_tous_affiches(lancer, graphe, monkeypatch):
    rayon = Rayon("Padel")
    anne = Vendeur("Durand", "Anne", "0655667788", "anne.durand@exemple.fr",
                   date(2025, 3, 3), 1, rayon)
    graphe.secteur.ajouter_rayon(rayon)
    graphe.secteur.ajouter_vendeur(anne)
    graphe.paul.ajouter_vente(25.0)
    anne.ajouter_vente(150.0)
    monkeypatch.setattr("enseigne.__main__.creer_enseigne_demo", lambda: graphe.enseigne)

    fiches = lancer("fiche", "durand")
    assert [ligne for ligne in fiches if ligne.startswith("Vendeur")] == [
        "Vendeur : Paul Durand", "Vendeur : Anne Durand",
    ]
    assert "- Tél : 0611223344" in fiches
    assert "- Tél : 0655667788" in fiches
    assert lancer("montants", "--vendeur", "durand") == [
        "Paul Durand (rayon Badminton) : 25.00 €",
        "Anne Durand (rayon Padel) : 150.00 €",
    ]


def test_clients(lancer):
    lignes = lancer("clients")
    assert len(lignes) == 1 + 24 + 1
    assert lignes[1] == "Alice Fauvel 11 383.14 €"
    assert lignes[-1] == "Montant moyen par client : 3137.01 €"


def test_produits(lancer):
    lignes = lancer("produits")
    assert len(lignes) == 1 + 80
    assert lignes[1] == "P001 VTT semi-rigide 29 pouces 749.00 € VTT Sport+ Lyon"


def test_achat(lancer):
    lignes = lancer("achat", "Fauvel", "P001", "--quantite", "2")
    assert "VTT semi-rigide 29 pouces" in lignes[0]
    assert "1498.00 €" in lignes[0]
    assert lignes[1:4] == [
        "Vendeur crédité : Hugo Valmont (rayon VTT)",
        "Montant avant : 7424.10 €",
        "Montant après : 8922.10 €",
    ]
    assert "rien n'est enregistré" in lignes[4]


def test_achat_d_un_exemplaire_par_defaut(lancer):
    """Chaque lancement repart des données de démonstration : le premier achat ne reste pas."""
    for _ in range(2):
        lignes = lancer("achat", "Fauvel", "p001")
        assert "749.00 €" in lignes[0]
        assert lignes[2:4] == ["Montant avant : 7424.10 €", "Montant après : 8173.10 €"]


def test_rayon_inconnu(capsys):
    assert main(["montants", "--rayon", "zzz"]) == 1
    sortie = capsys.readouterr()
    assert sortie.out == ""
    assert sortie.err.count("VTT") == 1
    for nom in ("Vélo de route", "Tennis", "Ski", "Kayak"):
        assert nom in sortie.err


@pytest.mark.parametrize("arguments", [
    ["fiche", "zzz"],
    ["achat", "zzz", "P001"],
    ["achat", "Fauvel", "zzz"],
    ["montants", "--secteur", "zzz"],
    ["montants", "--vendeur", "zzz"],
])
def test_recherche_sans_reponse(capsys, arguments):
    assert main(arguments) == 1
    sortie = capsys.readouterr()
    assert sortie.out == ""
    assert "zzz" in sortie.err
    assert "Traceback" not in sortie.err


@pytest.mark.parametrize("arguments", [
    ["achat", "Fauvel", "P001", "--quantite", "0"],
    ["achat", "Fauvel", "P001", "--quantite", "-1"],
    ["achat", "Fauvel", "P001", "--quantite", "deux"],
    ["montants", "--rayon", "VTT", "--secteur", "Ski"],
    ["zzz"],
])
def test_commande_mal_ecrite(capsys, arguments):
    with pytest.raises(SystemExit) as sortie:
        main(arguments)
    assert sortie.value.code == 2
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize("arguments", [
    [],
    ["vendeurs"],
    ["fiche", "valmont"],
    ["montants"],
    ["montants", "--rayon", "vtt"],
    ["montants", "--secteur", "cyclisme"],
    ["montants", "--vendeur", "valmont"],
    ["clients"],
    ["produits"],
    ["achat", "Fauvel", "P001"],
])
def test_sortie_en_cp1252(capsys, arguments):
    """Sous Windows, une sortie redirigée vers un fichier s'écrit en cp1252."""
    assert main(arguments) == 0
    sortie = capsys.readouterr().out
    assert sortie
    sortie.encode("cp1252")
