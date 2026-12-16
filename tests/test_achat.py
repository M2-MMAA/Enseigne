import pytest

from enseigne.achat import Achat
from enseigne.client import Client
from enseigne.enseigne import Enseigne
from enseigne.produit import Produit
from enseigne.rayon import Rayon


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
    lea.ajouter_achat(Achat(raquette, 2))  # 179.80
    paul.ajouter_achat(Achat(volant, 1))   # 12.50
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
