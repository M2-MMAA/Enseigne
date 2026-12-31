# Guide d'utilisation

Le programme `enseigne` montre une enseigne de matériel de sport : ses magasins, ses vendeurs, ses clients et leurs achats. Il s'utilise dans un terminal.

Il travaille sur des **données de démonstration**, toujours les mêmes : 3 magasins (Lyon, Grenoble, Nantes), 21 vendeurs, 24 clients et 323 achats. Rien n'est enregistré d'un lancement à l'autre.

## Installer

Il faut Python 3.9 ou plus récent, et Git.

**Windows (PowerShell)**

```powershell
git clone https://github.com/M2-MMAA/Enseigne.git
cd Enseigne
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
```

**Linux et macOS**

```bash
git clone https://github.com/M2-MMAA/Enseigne.git
cd Enseigne
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

L'installation se fait une seule fois. Ensuite, à chaque nouveau terminal, placez-vous dans le dossier `Enseigne` et activez l'environnement : `.\.venv\Scripts\Activate.ps1` sous Windows, `source .venv/bin/activate` sous Linux et macOS.

## Lancer

```console
enseigne
```
```text
Enseigne Sport+ (données de démonstration)
  Magasins : 3
  Secteurs : 9
  Rayons : 21
  Vendeurs : 21
  Clients : 24
  Achats : 323
[...]
```

La suite de l'affichage est la liste des commandes. `enseigne --help` affiche cette liste seule, et `enseigne montants --help` explique une commande en particulier.

| Commande | Ce qu'elle montre |
|---|---|
| `enseigne vendeurs` | les vendeurs, par magasin et par secteur |
| `enseigne fiche NOM` | la fiche signalétique d'un vendeur |
| `enseigne montants` | les montants des ventes, par rayon, secteur, magasin ou vendeur |
| `enseigne clients` | les clients et leurs montants moyens |
| `enseigne produits` | les produits, leur code et leur prix |
| `enseigne achat CLIENT CODE` | un achat, qui crédite le vendeur du rayon |

## Les commandes, par l'exemple

Dans les exemples, `[...]` remplace des lignes coupées pour la lecture.

### Voir les vendeurs

Chaque vendeur tient un rayon. Un des vendeurs de chaque secteur en est le responsable.

```console
enseigne vendeurs
```
```text
Sport+ Lyon
  Cyclisme
    Hugo Valmont (rayon VTT, responsable du secteur) : 7424.10 €
    Inès Carlier (rayon Vélo de route) : 14914.30 €
    Bastien Rocheval (rayon Accessoires vélo) : 704.40 €
  Raquettes
    Clara Montclar (rayon Tennis) : 698.80 €
    Yanis Belkacem (rayon Badminton, responsable du secteur) : 513.10 €
[...]
```

### Imprimer la fiche d'un vendeur

```console
enseigne fiche Valmont
```
```text
Vendeur : Hugo Valmont
  - Tél : 0639980101
  - Mail : hugo.valmont@exemple.fr
  - Montant des ventes : 7424.10 €
```

### Connaître les montants des ventes

Sans option, tous les montants s'affichent : chaque magasin, ses secteurs, leurs rayons, puis le total de l'enseigne.

```console
enseigne montants
```
```text
Sport+ Lyon : 27783.10 €
  Cyclisme : 23042.80 €
    VTT : 7424.10 €
    Vélo de route : 14914.30 €
    Accessoires vélo : 704.40 €
  Raquettes : 1211.90 €
    Tennis : 698.80 €
    Badminton : 513.10 €
[...]
Total : 75288.20 €
```

Pour **un rayon**, dans tous les magasins qui l'ont :

```console
enseigne montants --rayon VTT
```
```text
Sport+ Lyon, VTT : 7424.10 €
Sport+ Grenoble, VTT : 6003.90 €
Total : 13428.00 €
```

Pour **un secteur d'activité** :

```console
enseigne montants --secteur Cyclisme
```
```text
Sport+ Lyon, Cyclisme : 23042.80 €
Sport+ Grenoble, Cyclisme : 23559.80 €
Total : 46602.60 €
```

Pour **un vendeur** :

```console
enseigne montants --vendeur Diallo
```
```text
Aïcha Diallo (rayon Vélo de route) : 16932.00 €
```

Une seule de ces trois options à la fois.

### Connaître les achats des clients

La dernière ligne est le montant moyen par client : le total des achats divisé par le nombre de clients.

```console
enseigne clients
```
```text
Client            Achats  Montant moyen d'un achat
Alice Fauvel      11      383.14 €
Bruno Marchetti   20      238.54 €
Camille Perrault  19      99.43 €
David Nguyen      18      229.52 €
[...]
Montant moyen par client : 3137.01 €
```

### Trouver un produit et son code

```console
enseigne produits
```
```text
Code  Libellé                         Prix      Rayon             Magasin
P001  VTT semi-rigide 29 pouces       749.00 €  VTT               Sport+ Lyon
P002  Casque de VTT                   59.90 €   VTT               Sport+ Lyon
P003  Gants longs                     24.90 €   VTT               Sport+ Lyon
P004  Pneu tout-terrain               34.50 €   VTT               Sport+ Lyon
[...]
```

### Faire un achat

Donnez le nom du client et le code du produit. Le montant de l'achat s'ajoute aux ventes du vendeur qui tient le rayon.

```console
enseigne achat Fauvel P001 --quantite 2
```
```text
Achat de 2 × VTT semi-rigide 29 pouces le 04/01/2027 10:30 (montant : 1498.00 €)
Vendeur crédité : Hugo Valmont (rayon VTT)
  Montant avant : 7424.10 €
  Montant après : 8922.10 €
Données de démonstration : rien n'est enregistré d'un lancement à l'autre.
```

Sans `--quantite`, le client achète un seul exemplaire.

## Écrire les noms

- Les majuscules et les accents ne comptent pas : `velo de route` trouve le rayon « Vélo de route ».
- Le nom doit être entier : `velo` ne suffit pas.
- Un nom qui contient une espace ou une apostrophe s'écrit entre guillemets :

```console
enseigne montants --secteur "sports d'eau"
```
```text
Sport+ Grenoble, Sports d'eau : 5787.00 €
Sport+ Nantes, Sports d'eau : 2275.00 €
Total : 8062.00 €
```

- Une personne se trouve par son nom de famille, ou par son prénom et son nom : `enseigne fiche "Hugo Valmont"`.

## En cas de problème

- **Le nom n'existe pas** : un message le dit et, pour un rayon ou un secteur, donne les noms possibles.

```console
enseigne montants --secteur Football
```
```text
Aucun secteur ne s'appelle « Football ». Secteurs : Cyclisme, Raquettes, Course et forme, Montagne, Sports d'eau.
```

- **`enseigne` n'est pas reconnu** : l'environnement virtuel n'est pas activé (voir « Installer »). Une fois l'environnement activé, `python -m enseigne` fait la même chose que `enseigne`.
- **PowerShell refuse d'exécuter `Activate.ps1`** : lancez une seule fois `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis réessayez.
