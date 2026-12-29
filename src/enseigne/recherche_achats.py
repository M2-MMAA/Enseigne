"""Recherche d'achats."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from enseigne.achat import Achat
    from enseigne.enseigne import Enseigne


def achats_entre(enseigne: Enseigne, debut: date, fin: date) -> List[Achat]:
    """Donne les achats faits entre deux dates.

    Args:
        enseigne: Enseigne à étudier.
        debut: Premier jour, compris.
        fin: Dernier jour, compris.

    Returns:
        Les achats de la période.
    """
    return [
        achat
        for client in enseigne.clients
        for achat in client.achats
        if debut <= achat.date.date() <= fin
    ]
