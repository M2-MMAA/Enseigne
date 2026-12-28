"""
Fichier : __main__.py
Description : Point d'entrée principal de l'application Enseigne : lit la commande et affiche.
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional, Sequence, Tuple

from enseigne.application import (
    Montant,
    RechercheError,
    chercher_vendeurs,
    enregistrer_achat,
    montants_rayon,
    montants_secteur,
)
from enseigne.demo import creer_enseigne_demo
from enseigne.enseigne import Enseigne


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Fonction principale appelée lors de l'exécution de la commande 'enseigne'.

    Args:
        argv: Arguments de la commande ; ceux du terminal s'ils ne sont pas donnés.

    Returns:
        Le code de sortie : 0 si tout va bien, 1 si une recherche échoue.

    Raises:
        SystemExit: Si la commande est mal écrite (code 2) ou si l'aide est demandée (code 0).
    """
    arguments = _creer_analyseur().parse_args(argv)
    enseigne = creer_enseigne_demo()
    try:
        arguments.commande(enseigne, arguments)
    except RechercheError as erreur:
        print(erreur, file=sys.stderr)
        return 1
    return 0


def _creer_analyseur() -> argparse.ArgumentParser:
    """Construit l'analyseur de la ligne de commande.

    Chaque sous-commande est reliée à sa fonction par ``set_defaults(commande=...)``.

    Returns:
        L'analyseur, avec toutes les sous-commandes.
    """
    analyseur = argparse.ArgumentParser(
        prog="enseigne", description="Gestion d'une enseigne de matériel de sport."
    )
    analyseur.set_defaults(commande=_afficher_accueil)
    commandes = analyseur.add_subparsers(title="commandes", metavar="COMMANDE")

    vendeurs = commandes.add_parser("vendeurs", help="les vendeurs, par magasin et par secteur")
    vendeurs.set_defaults(commande=_afficher_vendeurs)

    fiche = commandes.add_parser("fiche", help="la fiche signalétique d'un vendeur")
    fiche.add_argument("nom", metavar="NOM", help="nom ou « prénom nom » du vendeur")
    fiche.set_defaults(commande=_afficher_fiche)

    montants = commandes.add_parser(
        "montants", help="les montants des ventes par rayon, secteur, magasin ou vendeur"
    )
    choix = montants.add_mutually_exclusive_group()
    choix.add_argument("--rayon", metavar="NOM", help="seulement ce rayon")
    choix.add_argument("--secteur", metavar="NOM", help="seulement ce secteur")
    choix.add_argument("--vendeur", metavar="NOM", help="seulement ce vendeur")
    montants.set_defaults(commande=_afficher_montants)

    clients = commandes.add_parser("clients", help="les clients et leurs montants moyens")
    clients.set_defaults(commande=_afficher_clients)

    produits = commandes.add_parser("produits", help="les produits, leur code et leur prix")
    produits.set_defaults(commande=_afficher_produits)

    achat = commandes.add_parser("achat", help="un achat, qui crédite le vendeur du rayon")
    achat.add_argument("client", metavar="CLIENT", help="nom ou « prénom nom » du client")
    achat.add_argument("code", metavar="CODE", help="code du produit (P001...)")
    achat.add_argument(
        "--quantite", metavar="N", type=_lire_quantite, default=1,
        help="nombre d'exemplaires (1 par défaut)",
    )
    achat.set_defaults(commande=_faire_achat)
    return analyseur


def _lire_quantite(texte: str) -> int:
    """Lit la quantité d'un achat.

    Args:
        texte: Texte écrit dans la commande.

    Returns:
        La quantité.

    Raises:
        argparse.ArgumentTypeError: Si ce n'est pas un entier d'au moins 1.
    """
    try:
        quantite = int(texte)
    except ValueError:
        quantite = 0
    if quantite < 1:
        raise argparse.ArgumentTypeError(f"« {texte} » n'est pas un entier d'au moins 1")
    return quantite


def _afficher_accueil(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Affiche le nom de l'enseigne, ses effectifs et l'aide des commandes.

    Args:
        enseigne: Enseigne à montrer.
        arguments: Arguments de la commande.
    """
    secteurs = [secteur for magasin in enseigne.magasins for secteur in magasin.secteurs]
    print(f"Enseigne {enseigne.nom} (données de démonstration)")
    print(f"  Magasins : {len(enseigne.magasins)}")
    print(f"  Secteurs : {len(secteurs)}")
    print(f"  Rayons : {sum(len(secteur.rayons) for secteur in secteurs)}")
    print(f"  Vendeurs : {len(enseigne.liste_vendeurs())}")
    print(f"  Clients : {len(enseigne.clients)}")
    print(f"  Achats : {sum(len(client.achats) for client in enseigne.clients)}")
    print()
    print(_creer_analyseur().format_help(), end="")


def _afficher_vendeurs(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Affiche les vendeurs par magasin puis par secteur, et signale les responsables.

    Args:
        enseigne: Enseigne à montrer.
        arguments: Arguments de la commande.
    """
    for magasin in enseigne.magasins:
        print(magasin.nom)
        for secteur in magasin.secteurs:
            print(f"  {secteur.nom}")
            for vendeur in secteur.vendeurs:
                mention = ", responsable du secteur" if vendeur is secteur.responsable else ""
                print(
                    f"    {vendeur.prenom} {vendeur.nom} (rayon {vendeur.rayon.nom}{mention}) : "
                    f"{_euros(vendeur.montant_total())}"
                )


def _afficher_fiche(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Affiche la fiche signalétique du vendeur demandé, ou de chaque homonyme.

    Args:
        enseigne: Enseigne à montrer.
        arguments: Arguments de la commande, dont ``nom``.
    """
    for vendeur in chercher_vendeurs(enseigne, arguments.nom):
        print(vendeur.fiche_signaletique())


def _afficher_montants(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Affiche les montants des ventes : tous, ou ceux du rayon, du secteur ou du vendeur demandé.

    Args:
        enseigne: Enseigne à montrer.
        arguments: Arguments de la commande, dont ``rayon``, ``secteur`` et ``vendeur``.
    """
    if arguments.rayon is not None:
        _afficher_par_magasin(montants_rayon(enseigne, arguments.rayon))
    elif arguments.secteur is not None:
        _afficher_par_magasin(montants_secteur(enseigne, arguments.secteur))
    elif arguments.vendeur is not None:
        for vendeur in chercher_vendeurs(enseigne, arguments.vendeur):
            print(
                f"{vendeur.prenom} {vendeur.nom} (rayon {vendeur.rayon.nom}) : "
                f"{_euros(vendeur.montant_total())}"
            )
    else:
        _afficher_tous_les_montants(enseigne)


def _afficher_par_magasin(montants: List[Montant]) -> None:
    """Affiche un montant par ligne, puis leur total s'il y en a plusieurs.

    Args:
        montants: Montants d'un même rayon ou d'un même secteur.
    """
    for montant in montants:
        print(f"{montant.magasin}, {montant.nom} : {_euros(montant.montant)}")
    if len(montants) > 1:
        print(f"Total : {_euros(sum(montant.montant for montant in montants))}")


def _afficher_tous_les_montants(enseigne: Enseigne) -> None:
    """Affiche le montant de chaque magasin, de ses secteurs et de leurs rayons, puis le total.

    Args:
        enseigne: Enseigne à montrer.
    """
    total = 0.0
    for magasin in enseigne.magasins:
        montant_magasin = sum(secteur.montant_total() for secteur in magasin.secteurs)
        total += montant_magasin
        print(f"{magasin.nom} : {_euros(montant_magasin)}")
        for secteur in magasin.secteurs:
            print(f"  {secteur.nom} : {_euros(secteur.montant_total())}")
            for rayon in secteur.rayons:
                print(f"    {rayon.nom} : {_euros(rayon.montant_total())}")
    print(f"Total : {_euros(total)}")


def _afficher_clients(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Affiche les achats de chaque client, puis le montant moyen par client de l'enseigne.

    Args:
        enseigne: Enseigne à montrer.
        arguments: Arguments de la commande.
    """
    lignes = [("Client", "Achats", "Montant moyen d'un achat")]
    lignes += [
        (
            f"{client.prenom} {client.nom}",
            str(len(client.achats)),
            _euros(client.montant_moyen_achat()),
        )
        for client in enseigne.clients
    ]
    _afficher_tableau(lignes)
    print(f"Montant moyen par client : {_euros(enseigne.montant_moyen_par_client())}")


def _afficher_produits(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Affiche le code, le libellé, le prix, le rayon et le magasin de chaque produit.

    Args:
        enseigne: Enseigne à montrer.
        arguments: Arguments de la commande.
    """
    lignes = [("Code", "Libellé", "Prix", "Rayon", "Magasin")]
    lignes += [
        (produit.code, produit.libelle, _euros(produit.prix), rayon.nom, magasin.nom)
        for magasin in enseigne.magasins
        for secteur in magasin.secteurs
        for rayon in secteur.rayons
        for produit in rayon.produits
    ]
    _afficher_tableau(lignes)


def _faire_achat(enseigne: Enseigne, arguments: argparse.Namespace) -> None:
    """Fait un achat et affiche le montant du vendeur crédité, avant et après.

    Args:
        enseigne: Enseigne où se fait l'achat.
        arguments: Arguments de la commande, dont ``client``, ``code`` et ``quantite``.
    """
    # Relevés avant l'achat : le vendeur crédité n'est connu qu'après.
    montants_avant = [
        (vendeur, vendeur.montant_total()) for vendeur in enseigne.liste_vendeurs()
    ]
    achat = enregistrer_achat(enseigne, arguments.client, arguments.code, arguments.quantite)
    print(achat)
    for vendeur, montant_avant in montants_avant:
        if vendeur is achat.produit.rayon.vendeur:
            print(f"Vendeur crédité : {vendeur.prenom} {vendeur.nom} (rayon {vendeur.rayon.nom})")
            print(f"  Montant avant : {_euros(montant_avant)}")
            print(f"  Montant après : {_euros(vendeur.montant_total())}")
    print("Données de démonstration : rien n'est enregistré d'un lancement à l'autre.")


def _afficher_tableau(lignes: Sequence[Tuple[str, ...]]) -> None:
    """Affiche des lignes en colonnes alignées à gauche.

    Args:
        lignes: Lignes du tableau, titres compris, toutes de même longueur.
    """
    largeurs = [max(len(cellule) for cellule in colonne) for colonne in zip(*lignes)]
    for ligne in lignes:
        cellules = [cellule.ljust(largeur) for cellule, largeur in zip(ligne, largeurs)]
        print("  ".join(cellules).rstrip())


def _euros(montant: float) -> str:
    """Met un montant en forme.

    Args:
        montant: Montant, en euros.

    Returns:
        Le montant avec deux décimales, par exemple « 7424.10 € ».
    """
    return f"{montant:.2f} €"


if __name__ == "__main__":
    sys.exit(main())
