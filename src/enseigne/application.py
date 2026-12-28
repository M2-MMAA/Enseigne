"""
Fichier : application.py
Module : enseigne.application
Description : Recherches par nom et opérations sur l'enseigne, sans aucun affichage.
"""

from __future__ import annotations

import unicodedata
from typing import TYPE_CHECKING, Iterable, List, NamedTuple

if TYPE_CHECKING:
    from enseigne.achat import Achat
    from enseigne.client import Client
    from enseigne.enseigne import Enseigne
    from enseigne.personne import Personne
    from enseigne.produit import Produit
    from enseigne.vendeur import Vendeur


class RechercheError(ValueError):
    """Recherche sans réponse, ou avec plusieurs réponses quand il en faut une seule.

    Le message est en français et peut s'afficher tel quel.
    """


class Montant(NamedTuple):
    """Montant des ventes d'un rayon ou d'un secteur dans un magasin.

    Attributes:
        magasin: Nom du magasin.
        nom: Nom du rayon ou du secteur.
        montant: Montant total des ventes, en euros.
    """

    magasin: str
    nom: str
    montant: float


def chercher_vendeurs(enseigne: Enseigne, nom: str) -> List[Vendeur]:
    """Cherche les vendeurs qui portent un nom.

    Args:
        enseigne: Enseigne où chercher.
        nom: Nom de famille ou « prénom nom », sans tenir compte des majuscules ni des accents.

    Returns:
        Les vendeurs trouvés : plusieurs s'ils sont homonymes.

    Raises:
        RechercheError: Si aucun vendeur ne porte ce nom.
    """
    vendeurs = [vendeur for vendeur in enseigne.liste_vendeurs() if _correspond(vendeur, nom)]
    if not vendeurs:
        raise RechercheError(f"Aucun vendeur ne s'appelle « {nom.strip()} ».")
    return vendeurs


def montants_rayon(enseigne: Enseigne, nom: str) -> List[Montant]:
    """Donne le montant des ventes d'un rayon dans chaque magasin qui l'a.

    Args:
        enseigne: Enseigne où chercher.
        nom: Nom du rayon, sans tenir compte des majuscules ni des accents.

    Returns:
        Un montant par rayon trouvé, dans l'ordre des magasins.

    Raises:
        RechercheError: Si aucun magasin n'a ce rayon ; le message donne les noms des rayons.
    """
    montants = [
        Montant(magasin.nom, rayon.nom, rayon.montant_total())
        for magasin in enseigne.magasins
        for secteur in magasin.secteurs
        for rayon in secteur.rayons
        if _normaliser(rayon.nom) == _normaliser(nom)
    ]
    if not montants:
        noms = _enumerer(
            rayon.nom
            for magasin in enseigne.magasins
            for secteur in magasin.secteurs
            for rayon in secteur.rayons
        )
        raise RechercheError(f"Aucun rayon ne s'appelle « {nom.strip()} ». Rayons : {noms}.")
    return montants


def montants_secteur(enseigne: Enseigne, nom: str) -> List[Montant]:
    """Donne le montant des ventes d'un secteur dans chaque magasin qui l'a.

    Args:
        enseigne: Enseigne où chercher.
        nom: Nom du secteur, sans tenir compte des majuscules ni des accents.

    Returns:
        Un montant par secteur trouvé, dans l'ordre des magasins.

    Raises:
        RechercheError: Si aucun magasin n'a ce secteur ; le message donne les noms des secteurs.
    """
    montants = [
        Montant(magasin.nom, secteur.nom, secteur.montant_total())
        for magasin in enseigne.magasins
        for secteur in magasin.secteurs
        if _normaliser(secteur.nom) == _normaliser(nom)
    ]
    if not montants:
        noms = _enumerer(
            secteur.nom for magasin in enseigne.magasins for secteur in magasin.secteurs
        )
        raise RechercheError(f"Aucun secteur ne s'appelle « {nom.strip()} ». Secteurs : {noms}.")
    return montants


def enregistrer_achat(
    enseigne: Enseigne, client: str, code_produit: str, quantite: int
) -> Achat:
    """Fait acheter un produit à un client, ce qui crédite le vendeur du rayon.

    Args:
        enseigne: Enseigne où chercher le client et le produit.
        client: Nom de famille ou « prénom nom » du client.
        code_produit: Code du produit, sans tenir compte des majuscules.
        quantite: Nombre d'exemplaires achetés, au moins 1 ; il n'est pas contrôlé ici.

    Returns:
        L'achat créé.

    Raises:
        RechercheError: Si le client ou le produit n'existe pas, ou s'il y en a plusieurs.
        ValueError: Si le rayon du produit n'a pas de vendeur.
    """
    acheteur = _chercher_client(enseigne, client)
    produit = _chercher_produit(enseigne, code_produit)
    return acheteur.acheter(produit, quantite)


def _chercher_client(enseigne: Enseigne, nom: str) -> Client:
    """Cherche le seul client qui porte un nom.

    Args:
        enseigne: Enseigne où chercher.
        nom: Nom de famille ou « prénom nom ».

    Returns:
        Le client.

    Raises:
        RechercheError: Si aucun client ne porte ce nom, ou si plusieurs le portent.
    """
    clients = [client for client in enseigne.clients if _correspond(client, nom)]
    if not clients:
        raise RechercheError(f"Aucun client ne s'appelle « {nom.strip()} ».")
    if len(clients) > 1:
        noms = _enumerer(f"{client.prenom} {client.nom}" for client in clients)
        raise RechercheError(
            f"Plusieurs clients s'appellent « {nom.strip()} » : {noms}. "
            "Donnez le prénom et le nom."
        )
    return clients[0]


def _chercher_produit(enseigne: Enseigne, code: str) -> Produit:
    """Cherche le seul produit qui porte un code.

    Args:
        enseigne: Enseigne où chercher.
        code: Code du produit.

    Returns:
        Le produit.

    Raises:
        RechercheError: Si aucun produit ne porte ce code, ou si plusieurs le portent.
    """
    produits = [
        produit
        for magasin in enseigne.magasins
        for secteur in magasin.secteurs
        for rayon in secteur.rayons
        for produit in rayon.produits
        if _normaliser(produit.code) == _normaliser(code)
    ]
    if not produits:
        raise RechercheError(f"Aucun produit n'a le code « {code.strip()} ».")
    if len(produits) > 1:
        raise RechercheError(f"Plusieurs produits ont le code « {code.strip()} ».")
    return produits[0]


def _correspond(personne: Personne, nom: str) -> bool:
    """Dit si une personne porte un nom.

    Args:
        personne: Vendeur ou client.
        nom: Nom de famille ou « prénom nom ».

    Returns:
        ``True`` si le nom entier est celui de la personne.
    """
    noms = (personne.nom, f"{personne.prenom} {personne.nom}")
    return _normaliser(nom) in [_normaliser(nom_possible) for nom_possible in noms]


def _normaliser(texte: str) -> str:
    """Retire d'un texte les majuscules, les accents et les espaces autour.

    Args:
        texte: Texte à comparer.

    Returns:
        Le texte sous sa forme de comparaison.
    """
    decompose = unicodedata.normalize("NFD", texte.strip().casefold())
    return "".join(lettre for lettre in decompose if not unicodedata.combining(lettre))


def _enumerer(noms: Iterable[str]) -> str:
    """Met des noms à la suite, chacun une seule fois.

    Args:
        noms: Noms, avec des répétitions possibles.

    Returns:
        Les noms dans leur ordre d'apparition, séparés par des virgules.
    """
    return ", ".join(dict.fromkeys(noms))


if __name__ == "__main__":
    from enseigne.demo import creer_enseigne_demo

    enseigne_demo = creer_enseigne_demo()
    print(chercher_vendeurs(enseigne_demo, "valmont")[0])
    for ligne in montants_rayon(enseigne_demo, "velo de route"):
        print(f"{ligne.magasin}, {ligne.nom} : {ligne.montant:.2f} €")
    print(enregistrer_achat(enseigne_demo, "Fauvel", "p001", 2))
    try:
        montants_secteur(enseigne_demo, "zzz")
    except RechercheError as erreur:
        print(erreur)
