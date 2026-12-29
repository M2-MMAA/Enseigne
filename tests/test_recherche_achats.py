"""Tests de la recherche d'achats."""

from datetime import date, datetime

from enseigne.achat import Achat
from enseigne.client import Client
from enseigne.demo import creer_enseigne_demo
from enseigne.enseigne import Enseigne
from enseigne.produit import Produit
from enseigne.rayon import Rayon
from enseigne.recherche_achats import achats_entre


def test_achats_de_mars_demo() -> None:
    achats = achats_entre(creer_enseigne_demo(), date(2026, 3, 1), date(2026, 3, 31))
    assert len(achats) == 37


def test_achats_de_2026_demo() -> None:
    achats = achats_entre(creer_enseigne_demo(), date(2026, 1, 1), date(2026, 12, 31))
    assert len(achats) == 323


def test_bornes_comprises() -> None:
    raquette = Produit("P001", "Raquette", 89.90, Rayon("Tennis"))
    avant = Achat(raquette, 1, datetime(2026, 2, 28, 23, 59))
    premier = Achat(raquette, 1, datetime(2026, 3, 1, 0, 0))
    dernier = Achat(raquette, 1, datetime(2026, 3, 31, 23, 59))
    apres = Achat(raquette, 1, datetime(2026, 4, 1, 0, 0))
    client = Client("Martin", "Léa", "0600000000", "lea.martin@exemple.fr")
    for achat in (avant, premier, dernier, apres):
        client.ajouter_achat(achat)
    enseigne = Enseigne("Sport+")
    enseigne.ajouter_client(client)

    assert achats_entre(enseigne, date(2026, 3, 1), date(2026, 3, 31)) == [premier, dernier]
