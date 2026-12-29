# Dictionnaire des données

Chaque classe du [diagramme de classes](class.mmd), avec ses attributs. Les exemples viennent des données de démonstration (`python -m enseigne.demo`).

- **Types simples** : `str` (texte), `int` (nombre entier), `float` (nombre à virgule), `date` (jour), `datetime` (jour et heure).
- **Les autres types** sont des classes de ce dictionnaire : l'attribut est alors une association du diagramme, et porte le même nom.
- Les montants et les moyennes ne sont pas dans les tableaux : ce sont des méthodes, calculées à la demande. Seule exception, `montant_ventes`, que chaque vente fait augmenter.

## Enseigne

La racine du modèle : une marque de matériel de sport.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `nom` | `str` | Nom de l'enseigne | `Sport+` |
| `magasins` | liste de `Magasin` | Magasins de l'enseigne | 3 magasins |
| `clients` | liste de `Client` | Clients de l'enseigne | 24 clients |

## Magasin

Un magasin de l'enseigne, dans une ville.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `nom` | `str` | Nom du magasin | `Sport+ Lyon` |
| `ville` | `str` | Ville où se trouve le magasin | `Lyon` |
| `site_internet` | `SiteInternet` | Site Internet du magasin | `https://lyon.sport-plus.example` |
| `secteurs` | liste de `SecteurActivite` | Secteurs d'activité du magasin | Cyclisme, Raquettes, Course et forme |

## SiteInternet

Le site Internet d'un magasin.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `url` | `str` | Adresse du site ; elle commence par `http://` ou `https://`, sinon elle est refusée | `https://lyon.sport-plus.example` |

## SecteurActivite

Un secteur d'activité d'un magasin, qui regroupe des rayons.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `nom` | `str` | Nom du secteur | `Cyclisme` |
| `rayons` | liste de `Rayon` | Rayons du secteur | VTT, Vélo de route, Accessoires vélo |
| `vendeurs` | liste de `Vendeur` | Vendeurs dédiés au secteur | Valmont, Carlier, Rocheval |
| `responsable` | `Vendeur` ou `None` | Vendeur responsable du secteur, choisi parmi ses vendeurs ; `None` tant qu'il n'est pas désigné | Valmont |

## Rayon

Un rayon d'un secteur, tenu par un seul vendeur.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `compteur` | `int` | Nombre de rayons qui existent ; attribut de la classe, partagé par tous les rayons | `21` |
| `code_rayon` | `str` | Code du rayon, tiré du compteur à sa création | `RAY-001` |
| `nom` | `str` | Nom du rayon | `VTT` |
| `produits` | liste de `Produit` | Produits proposés dans le rayon | 4 produits |
| `vendeur` | `Vendeur` ou `None` | Vendeur qui tient le rayon ; `None` tant qu'il n'est pas affecté | Valmont |

## Produit

Un produit vendu dans un rayon.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `code` | `str` | Code qui identifie le produit | `P001` |
| `libelle` | `str` | Nom du produit, tel qu'il s'affiche | `VTT semi-rigide 29 pouces` |
| `prix` | `float` | Prix d'un exemplaire, en euros | `749.00` |
| `rayon` | `Rayon` | Rayon qui propose le produit | VTT |

## Personne

Ce que les vendeurs et les clients ont en commun. Classe abstraite : on ne crée jamais une `Personne` seule.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `nom` | `str` | Nom de famille | `Valmont` |
| `prenom` | `str` | Prénom | `Hugo` |
| `tel` | `str` | Numéro de téléphone ; du texte, pour garder le zéro du début | `0639980101` |
| `mail` | `str` | Adresse électronique | `hugo.valmont@exemple.fr` |

## Vendeur

Un vendeur, qui tient un rayon. Il a aussi les attributs de `Personne`.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `date_prise_fonction` | `date` | Jour où le vendeur a pris son poste | `2016-05-02` |
| `indice_salaire` | `int` | Indice du vendeur dans la grille des salaires | `3` |
| `montant_ventes` | `float` | Montant cumulé de ses ventes, en euros ; il augmente à chaque achat dans son rayon | `7424.10` |
| `rayon` | `Rayon` | Rayon tenu par le vendeur, un seul | VTT |

## Client

Un client de l'enseigne. Il a aussi les attributs de `Personne`.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `achats` | liste de `Achat` | Achats faits par le client | 11 achats |

## Achat

L'achat d'un produit par un client.

| Attribut | Type | Ce qu'il représente | Exemple |
|---|---|---|---|
| `quantite` | `int` | Nombre d'exemplaires achetés | `1` |
| `date` | `datetime` | Jour et heure de l'achat | `2026-01-08 09:06` |
| `produit` | `Produit` | Produit acheté | Pagaie double |
