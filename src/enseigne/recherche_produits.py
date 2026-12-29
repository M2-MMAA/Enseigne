"""Recherche de produits."""

from __future__ import annotations

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from enseigne.enseigne import Enseigne
    from enseigne.produit import Produit


def rechercher_produits(enseigne: Enseigne, texte: str) -> List[Produit]:
    """Donne les produits dont le libellé contient un texte.

    Args:
        enseigne: Enseigne à étudier.
        texte: Texte cherché, en majuscules ou en minuscules.

    Returns:
        Les produits trouvés, dans l'ordre des magasins.
    """
    texte_cherche = texte.lower()
    return [
        produit
        for magasin in enseigne.magasins
        for secteur in magasin.secteurs
        for rayon in secteur.rayons
        for produit in rayon.produits
        if texte_cherche in produit.libelle.lower()
    ]
