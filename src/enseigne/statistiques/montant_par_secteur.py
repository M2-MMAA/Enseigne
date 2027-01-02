"""Montant des ventes par secteur d'activité."""

from __future__ import annotations

from typing import TYPE_CHECKING, Dict

if TYPE_CHECKING:
    from enseigne.enseigne import Enseigne


def montant_par_secteur(enseigne: Enseigne) -> Dict[str, float]:
    """Calcule le montant total des ventes de chaque secteur, tous magasins confondus.

    Args:
        enseigne: Enseigne à étudier.

    Returns:
        Pour chaque nom de secteur, son montant total en euros.
    """
    montants: Dict[str, float] = {}
    for magasin in enseigne.magasins:
        for secteur in magasin.secteurs:
            montants[secteur.nom] = montants.get(secteur.nom, 0.0) + secteur.montant_total()
    return montants