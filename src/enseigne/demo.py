"""
Fichier : demo.py
Module : enseigne.demo
Description : Construit une enseigne fictive, toujours la même pour une graine donnée.
"""

from __future__ import annotations

import random
import unicodedata
from datetime import date, datetime, timedelta
from itertools import count
from typing import Dict, Iterator, List, Tuple

from enseigne.achat import Achat
from enseigne.client import Client
from enseigne.enseigne import Enseigne
from enseigne.magasin import Magasin
from enseigne.produit import Produit
from enseigne.rayon import Rayon
from enseigne.secteur_activite import SecteurActivite
from enseigne.site_internet import SiteInternet
from enseigne.vendeur import Vendeur

PREMIER_JOUR = date(2026, 1, 1)
DERNIER_JOUR = date(2026, 11, 15)

# Secteur -> rayon -> produits (libellé, prix en euros).
CATALOGUE: Dict[str, Dict[str, List[Tuple[str, float]]]] = {
    "Cyclisme": {
        "VTT": [
            ("VTT semi-rigide 29 pouces", 749.00),
            ("Casque de VTT", 59.90),
            ("Gants longs", 24.90),
            ("Pneu tout-terrain", 34.50),
        ],
        "Vélo de route": [
            ("Vélo de route aluminium", 999.00),
            ("Cuissard à bretelles", 64.90),
            ("Maillot à manches courtes", 39.90),
        ],
        "Accessoires vélo": [
            ("Antivol en U", 32.90),
            ("Pompe à pied", 22.50),
            ("Éclairage avant et arrière", 27.90),
            ("Bidon 750 ml", 7.90),
            ("Kit de réparation", 9.50),
        ],
    },
    "Raquettes": {
        "Tennis": [
            ("Raquette de tennis", 89.90),
            ("Tube de 4 balles", 6.90),
            ("Sac de tennis", 45.00),
            ("Cordage 12 m", 14.90),
        ],
        "Badminton": [
            ("Raquette de badminton", 49.90),
            ("Boîte de 6 volants", 12.50),
            ("Filet portable", 39.00),
        ],
    },
    "Course et forme": {
        "Course à pied": [
            ("Chaussures de course", 109.90),
            ("Short de course", 24.90),
            ("Montre cardio", 149.00),
            ("Ceinture porte-gourde", 19.90),
        ],
        "Fitness": [
            ("Tapis de sol", 21.90),
            ("Paire d'haltères 5 kg", 34.90),
            ("Corde à sauter", 9.90),
            ("Bandes élastiques", 14.50),
        ],
    },
    "Montagne": {
        "Ski": [
            ("Skis de piste", 329.00),
            ("Chaussures de ski", 189.00),
            ("Masque de ski", 49.90),
            ("Bâtons de ski", 29.90),
        ],
        "Randonnée": [
            ("Chaussures de randonnée", 119.00),
            ("Sac à dos 40 L", 84.90),
            ("Bâtons télescopiques", 39.90),
            ("Gourde isotherme", 18.90),
            ("Tente 2 places", 139.00),
        ],
        "Escalade": [
            ("Chaussons d'escalade", 79.90),
            ("Baudrier", 54.90),
            ("Corde 60 m", 129.00),
        ],
    },
    "Sports d'eau": {
        "Natation": [
            ("Lunettes de natation", 16.90),
            ("Bonnet en silicone", 8.90),
            ("Maillot de bain", 27.90),
            ("Planche de natation", 11.90),
        ],
        "Kayak": [
            ("Kayak gonflable 2 places", 349.00),
            ("Pagaie double", 44.90),
            ("Gilet d'aide à la flottabilité", 52.00),
        ],
    },
}

# Nom, ville, URL du site et secteurs de chaque magasin.
MAGASINS: List[Tuple[str, str, str, List[str]]] = [
    ("Sport+ Lyon", "Lyon", "https://lyon.sport-plus.example",
     ["Cyclisme", "Raquettes", "Course et forme"]),
    ("Sport+ Grenoble", "Grenoble", "https://grenoble.sport-plus.example",
     ["Montagne", "Cyclisme", "Sports d'eau"]),
    ("Sport+ Nantes", "Nantes", "https://nantes.sport-plus.example",
     ["Sports d'eau", "Raquettes", "Course et forme"]),
]

# Prénom et nom : un vendeur par rayon, dans l'ordre des magasins.
VENDEURS: List[Tuple[str, str]] = [
    ("Hugo", "Valmont"), ("Inès", "Carlier"), ("Bastien", "Rocheval"),
    ("Clara", "Montclar"), ("Yanis", "Belkacem"), ("Élodie", "Fontanel"),
    ("Victor", "Lagarde"), ("Nora", "Santini"), ("Gaspard", "Tournier"),
    ("Manon", "Escoffier"), ("Rémi", "Castagne"), ("Aïcha", "Diallo"),
    ("Florian", "Pelissier"), ("Solène", "Kervella"), ("Damien", "Oriol"),
    ("Louise", "Brochard"), ("Karim", "Haddad"), ("Margaux", "Tessier"),
    ("Adrien", "Vasseur"), ("Pauline", "Guichard"), ("Simon", "Lacombe"),
]

CLIENTS: List[Tuple[str, str]] = [
    ("Alice", "Fauvel"), ("Bruno", "Marchetti"), ("Camille", "Perrault"),
    ("David", "Nguyen"), ("Emma", "Charpentier"), ("Fabien", "Lemoine"),
    ("Gaëlle", "Rivoire"), ("Henri", "Desmarets"), ("Iris", "Colombani"),
    ("Jules", "Baudry"), ("Katia", "Novak"), ("Lucas", "Ferreira"),
    ("Maya", "Bouvier"), ("Nicolas", "Aubertin"), ("Océane", "Lefort"),
    ("Pierre", "Chastain"), ("Quentin", "Morel"), ("Rose", "Delmas"),
    ("Samuel", "Pichon"), ("Tess", "Garnier"), ("Ugo", "Bellini"),
    ("Valérie", "Sauvage"), ("William", "Roussel"), ("Zoé", "Tanguy"),
]


def creer_enseigne_demo(graine: int = 2026) -> Enseigne:
    """Construit l'enseigne de démonstration : magasins, vendeurs, clients et achats.

    Les magasins, les rayons, les produits et les noms sont fixes. La graine décide des
    achats, des responsables, des dates de prise de fonction et des indices de salaire.
    Seuls les ``code_rayon`` changent d'un appel à l'autre (compteur de ``Rayon``).

    Args:
        graine: Graine du tirage au hasard ; la même graine donne la même enseigne.

    Returns:
        L'enseigne de démonstration.
    """
    hasard = random.Random(graine)
    enseigne = Enseigne("Sport+")
    identites = iter(enumerate(VENDEURS, start=1))
    numeros_produits = count(1)
    for nom, ville, url, noms_secteurs in MAGASINS:
        magasin = Magasin(nom, ville, SiteInternet(url))
        for nom_secteur in noms_secteurs:
            magasin.ajouter_secteur(
                _creer_secteur(nom_secteur, identites, numeros_produits, hasard)
            )
        enseigne.ajouter_magasin(magasin)
    for client in _creer_clients():
        enseigne.ajouter_client(client)

    produits = [
        produit
        for magasin in enseigne.magasins
        for secteur in magasin.secteurs
        for rayon in secteur.rayons
        for produit in rayon.produits
    ]
    dates = sorted(_tirer_date_achat(hasard) for _ in range(hasard.randint(300, 500)))
    for date_achat in dates:
        _enregistrer_achat(
            hasard.choice(enseigne.clients),
            hasard.choice(produits),
            hasard.randint(1, 3),
            date_achat,
        )
    return enseigne


def _creer_secteur(
    nom: str,
    identites: Iterator[Tuple[int, Tuple[str, str]]],
    numeros_produits: Iterator[int],
    hasard: random.Random,
) -> SecteurActivite:
    """Construit un secteur du catalogue, avec ses rayons, produits, vendeurs et responsable.

    Args:
        nom: Nom du secteur dans ``CATALOGUE``.
        identites: Numéros, prénoms et noms des vendeurs pas encore affectés.
        numeros_produits: Numéros des produits à venir, dont on tire leur code.
        hasard: Générateur de la démonstration.

    Returns:
        Le secteur complet.
    """
    secteur = SecteurActivite(nom)
    for nom_rayon, articles in CATALOGUE[nom].items():
        rayon = Rayon(nom_rayon)
        secteur.ajouter_rayon(rayon)
        for libelle, prix in articles:
            Produit(f"P{next(numeros_produits):03d}", libelle, prix, rayon)
        numero, (prenom, nom_vendeur) = next(identites)
        prise_fonction = date(2015, 1, 1) + timedelta(days=hasard.randrange(10 * 365))
        secteur.ajouter_vendeur(
            Vendeur(nom_vendeur, prenom, f"06399801{numero:02d}", _creer_mail(prenom, nom_vendeur),
                    prise_fonction, hasard.randint(1, 5), rayon)
        )
    secteur.responsable = hasard.choice(secteur.vendeurs)
    return secteur


def _creer_clients() -> List[Client]:
    """Construit les clients de la démonstration, sans achat.

    Returns:
        Les clients, dans l'ordre de ``CLIENTS``.
    """
    return [
        Client(nom, prenom, f"06399802{numero:02d}", _creer_mail(prenom, nom))
        for numero, (prenom, nom) in enumerate(CLIENTS, start=1)
    ]


def _creer_mail(prenom: str, nom: str) -> str:
    """Construit une adresse électronique fictive, sans accent.

    Args:
        prenom: Prénom de la personne.
        nom: Nom de la personne.

    Returns:
        L'adresse « prenom.nom@exemple.fr ».
    """
    decompose = unicodedata.normalize("NFD", f"{prenom}.{nom}".lower())
    return decompose.encode("ascii", "ignore").decode("ascii") + "@exemple.fr"


def _tirer_date_achat(hasard: random.Random) -> datetime:
    """Tire la date d'un achat, entre 9 h et 18 h 59, un jour de la période.

    Args:
        hasard: Générateur de la démonstration.

    Returns:
        Une date entre ``PREMIER_JOUR`` et ``DERNIER_JOUR`` inclus.
    """
    jour = PREMIER_JOUR + timedelta(days=hasard.randint(0, (DERNIER_JOUR - PREMIER_JOUR).days))
    return datetime(jour.year, jour.month, jour.day, hasard.randint(9, 18), hasard.randint(0, 59))


def _enregistrer_achat(
    client: Client, produit: Produit, quantite: int, date_achat: datetime
) -> None:
    """Ajoute un achat au client et crédite le vendeur du rayon du produit.

    Args:
        client: Client qui achète.
        produit: Produit acheté.
        quantite: Nombre d'exemplaires achetés.
        date_achat: Date et heure de l'achat.

    Raises:
        ValueError: Si le rayon du produit n'a pas de vendeur.
    """
    vendeur = produit.rayon.vendeur
    if vendeur is None:
        raise ValueError(f"Le rayon {produit.rayon.nom} n'a pas de vendeur")
    achat = Achat(produit, quantite, date_achat)
    client.ajouter_achat(achat)
    vendeur.ajouter_vente(achat.montant())


if __name__ == "__main__":
    enseigne_demo = creer_enseigne_demo()
    secteurs = [secteur for magasin in enseigne_demo.magasins for secteur in magasin.secteurs]
    vendeurs = [vendeur for secteur in secteurs for vendeur in secteur.vendeurs]
    print(f"Enseigne {enseigne_demo.nom}")
    print(f"  Magasins : {len(enseigne_demo.magasins)}")
    print(f"  Rayons : {sum(len(secteur.rayons) for secteur in secteurs)}")
    print(f"  Vendeurs : {len(vendeurs)}")
    print(f"  Clients : {len(enseigne_demo.clients)}")
    print(f"  Achats : {sum(len(client.achats) for client in enseigne_demo.clients)}")
    print("Montant des ventes par vendeur :")
    for vendeur in vendeurs:
        print(f"  {vendeur.prenom} {vendeur.nom} ({vendeur.rayon.nom}) : "
              f"{vendeur.montant_ventes:.2f} €")
