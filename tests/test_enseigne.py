from datetime import date

import pytest

from enseigne.achat import Achat
from enseigne.client import Client
from enseigne.enseigne import Enseigne
from enseigne.magasin import Magasin
from enseigne.produit import Produit
from enseigne.rayon import Rayon
from enseigne.secteur_activite import SecteurActivite
from enseigne.site_internet import SiteInternet
from enseigne.vendeur import Vendeur


@pytest.fixture
def enseigne() -> Enseigne:
    return Enseigne("Sport+")


def _client(nom: str) -> Client:
    return Client(nom, "Test", "0600000000", f"{nom.lower()}@exemple.fr")


def test_montant_moyen_sans_client(enseigne: Enseigne) -> None:
    assert enseigne.montant_moyen_par_client() == 0.0


def test_montant_moyen_deux_clients(enseigne: Enseigne) -> None:
    rayon = Rayon("Tennis")
    raquette = Produit("P001", "Raquette", 89.90, rayon)
    volant = Produit("P002", "Volant", 12.50, rayon)
    lea, paul = _client("Martin"), _client("Durand")
    lea.ajouter_achat(Achat(raquette, 2))
    paul.ajouter_achat(Achat(volant, 1))
    enseigne.ajouter_client(lea)
    enseigne.ajouter_client(paul)
    assert enseigne.montant_moyen_par_client() == pytest.approx(96.15)


def test_client_sans_achat_compte_dans_la_moyenne(enseigne: Enseigne) -> None:
    raquette = Produit("P001", "Raquette", 100.0, Rayon("Tennis"))
    acheteur, inactif = _client("Martin"), _client("Durand")
    acheteur.ajouter_achat(Achat(raquette, 1))
    enseigne.ajouter_client(acheteur)
    enseigne.ajouter_client(inactif)
    assert enseigne.montant_moyen_par_client() == pytest.approx(50.0)


def test_liste_vendeurs_sans_magasin(enseigne: Enseigne) -> None:
    assert enseigne.liste_vendeurs() == []


def test_liste_vendeurs_de_tous_les_magasins(graphe) -> None:
    magasin = Magasin("Sport Nantes", "Nantes", SiteInternet("https://www.sport-nantes.fr"))
    secteur = SecteurActivite("Cyclisme")
    lucie = Vendeur("Petit", "Lucie", "0633445566", "lucie.petit@exemple.fr",
                    date(2025, 9, 1), 1, Rayon("VTT"))
    secteur.ajouter_vendeur(lucie)
    magasin.ajouter_secteur(secteur)
    graphe.enseigne.ajouter_magasin(magasin)
    assert graphe.enseigne.liste_vendeurs() == [graphe.jean, graphe.paul, lucie]
