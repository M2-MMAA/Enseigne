"""Vendeurs par ancienneté."""

from __future__ import annotations

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from enseigne.enseigne import Enseigne
    from enseigne.vendeur import Vendeur


def vendeurs_par_anciennete(enseigne: Enseigne) -> List[Vendeur]:
    """Trie les vendeurs par date de prise de fonction.

    Args:
        enseigne: Enseigne à étudier.

    Returns:
        Tous les vendeurs, du plus ancien au plus récent.
    """
    return sorted(
        enseigne.liste_vendeurs(),
        key=lambda vendeur: vendeur.date_prise_fonction,
    )
