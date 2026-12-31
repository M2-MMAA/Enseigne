# Enseigne
TD0 M2 MMAA INFO901 : Enseigne

## Description
Ce projet consiste à créer une application pour gérer une enseigne de matériel de sport disposant de plusieurs magasins en France. L'application permet de structurer les magasins en secteurs d'activités et en rayons, de gérer les vendeurs (affectation, suivi des ventes, fiches signalétiques) ainsi que les clients.

## Installation à partir d'un terminal

Copiez les lignes une par une. Les deux lignes qui contiennent `venv` créent puis activent un environnement virtuel, pour ne rien installer dans le Python de votre ordinateur. Quand il est actif, `(.venv)` s'affiche au début de la ligne ; il faut le réactiver dans chaque nouveau terminal.

### Sur Linux et macOS
```bash
git clone https://github.com/M2-MMAA/Enseigne.git
cd Enseigne
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

### Sur Windows (PowerShell)
```powershell
git clone https://github.com/M2-MMAA/Enseigne.git
cd Enseigne
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
```

> Si `py` n'est pas reconnu, utilisez `python -m venv .venv`.

> Si PowerShell refuse d'exécuter `Activate.ps1`, lancez une seule fois `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, puis réessayez.

## Utilisation

Après avoir suivi les étapes ci-dessus (environnement virtuel activé), exécutez la commande suivante :
```console
enseigne
```

- **[Guide d'utilisation](doc/UTILISATION.md)** : toutes les commandes, avec un exemple de chacune.
- **[Dictionnaire des données](doc/DICTIONNAIRE.md)** : chaque classe et ses attributs.

## Lancer les tests et les démonstrations

Environnement virtuel activé, depuis la racine du projet, installez une seule fois les outils de test :
```console
python -m pip install -e ".[dev]"
```

| Commande | Ce qu'elle fait |
|---|---|
| `python -m pytest -q` | lance tous les tests du dossier `tests/` |
| `python -m mypy` | vérifie les types (`src/` et `tests/`) |
| `python -m enseigne.rayon` | lance la démonstration d'une classe (remplacez `rayon` par le nom du module) |

Les tests et la vérification des types tournent aussi sur GitHub (Python 3.9 et 3.13) à chaque Pull Request : une PR ne peut être fusionnée que s'ils sont verts.

## Affichage des diagrammes UML

Les diagrammes UML sont écrits dans le langage [Mermaid](https://mermaid.js.org/intro/).

Ils existent aussi en PDF, dans [`doc/pdf/`](doc/pdf) : [classes](doc/pdf/class.pdf), [cas d'utilisation](doc/pdf/use_case.pdf), [séquence](doc/pdf/sequence.pdf) et [Gantt des sprints](doc/pdf/gantt.pdf).

Pour les visualiser directement dans votre navigateur à l'aide du script de documentation, exécutez les commandes suivantes depuis la racine du projet :

**Sur Linux et macOS :**
```bash
# Afficher le diagramme de classe
python3 ./doc/mermaid.py ./doc/class.mmd

# Afficher le diagramme de cas d'utilisation
python3 ./doc/mermaid.py ./doc/use_case.mmd

# Afficher le diagramme de séquence
python3 ./doc/mermaid.py ./doc/sequence.mmd

# Afficher la roadmap (Gantt des sprints)
python3 ./doc/mermaid.py ./doc/gantt.mmd
```

**Sur Windows (PowerShell) :**
```powershell
# Afficher le diagramme de classe
python ./doc/mermaid.py ./doc/class.mmd

# Afficher le diagramme de cas d'utilisation
python ./doc/mermaid.py ./doc/use_case.mmd

# Afficher le diagramme de séquence
python ./doc/mermaid.py ./doc/sequence.mmd

# Afficher la roadmap (Gantt des sprints)
python ./doc/mermaid.py ./doc/gantt.mmd
```

## Structure du projet
```text
Enseigne/
├── .github/
│   ├── CODEOWNERS        # Responsables GitHub qui valident les Pull Requests
│   └── workflows/
│       └── tests.yml     # Lance les tests à chaque Pull Request
├── doc/                  # Documentation (guide d'utilisation, dictionnaire des données, diagrammes UML Mermaid + script d'affichage)
├── src/
│   └── enseigne/
│       ├── __init__.py   # Fichier d'initialisation des modules
│       ├── __main__.py   # Fichier d'entrée de notre programme
│       └── rayon.py, …   # Un fichier par classe (voir « Organisation des membres »)
├── tests/                # Tests (pytest)
├── .gitattributes        # Normalisation des fins de ligne (LF dans le dépôt)
├── .gitignore            # Liste des fichiers et dossiers non suivis par Git
├── CONTRIBUTING.md       # Guide pour contribuer (branches, Pull Requests, problèmes fréquents)
├── LICENSE               # Conditions d'utilisation de votre projet
├── README.md             # Explication du projet
└── pyproject.toml        # Fichier de configuration
```

## Organisation des membres

| Rôle | Personnes |
|----------|-------------|
| GITHUB | Mathis, Josquin, Raoul |
| Dictionnaire des données | Raoul |
| Diagramme UML (Use Case) | Judith |
| Diagramme UML (Séquence) | Anaïs |
| Diagramme UML (Classe) | Salihou + Mathis |
| Diagrammes en PDF | Raoul |
| Scrum Master |  Jodie + Séphora |
| Product Owner | Dimitri + Mathis |
| Programme principal | Raoul |
| Doc d'utilisation | Raoul |

Le détail des tâches est dans l'onglet **Issues** : chaque issue nomme la personne, le fichier, l'échéance, une étiquette de priorité (`indispensable`, `souhaitable`, `bonus`) et un *milestone* par sprint (le calendrier : `doc/gantt.mmd`). Une issue « à attribuer » attend un volontaire : propose-toi en commentaire.



| Classe | Personnes |
|----------|-------------|
| Personne | Raoul |
| Client | Lilou |
| Achat| Séphora |
| Produit | Dimitri |
| Enseigne | Mathieu |
| Vendeur | Mathis, Josquin |
| Rayon | Mathis |
| SecteurActivite | Yoliza |
| Magasin | Jodie |
| SiteInternet | Judith |



## Comment contribuer

> **Règle d'or :** on ne pousse jamais directement sur `main`. Chaque modification passe par une branche personnelle, puis par une Pull Request validée par un responsable GitHub.

Avant votre première contribution, lisez le guide **[CONTRIBUTING.md](CONTRIBUTING.md)** : il explique pas à pas comment préparer son poste, nommer sa branche et sa Pull Request, proposer ses modifications, et quoi faire en cas de problème.

## Livraisons

Chaque livraison est un **tag** posé sur `main` par les responsables GitHub à la date limite, nommé d'après la semaine de l'année (`S42`…). La version rendue est la branche `TD01` (date limite : 08/01/2027). Le code livré est consultable dans l'onglet **Releases** du dépôt, ou via le menu de sélection des branches et tags.

Une PR fusionnée après la date limite part simplement dans la livraison suivante.

## Conventions d'écriture du code
- Le nom des classes utilise le **PascalCase**.
- Les méthodes, fonctions et variables utilisent le **snake_case**.
- Un seul fichier par classe, et le nom du fichier sera en snake_case (exemple : pour la classe `SecteurActivite`, le fichier s'appellera `secteur_activite.py`).
- Les fonctions et méthodes seront typées et documentées en utilisant le standard PEP 8 de Python.

  Exemple :
  ```python
  """
  Classe : ClassTemplate
  Module : 
  Description : Permet d'avoir une ossature pour toutes mes classes
  """
  class ClassTemplate:
      def __init__(self, aValeurAttribut01: type1, aValeurAttribut02: type2) -> None:
          """Constructeur de la classe ClassTemplate.
              
          Args:
              aValeurAttribut01: Description de aValeurAttribut01.
              aValeurAttribut02: Description de aValeurAttribut02.
          """
          self.attribut01 = aValeurAttribut01
          self.attribut02 = aValeurAttribut02

      def __str__(self) -> str:
          chaine = "Ma manière d'afficher la classe ClassTemplate\n"
          chaine += "attribut01=" + str(self.attribut01) + "\n"
          chaine += "attribut02=" + str(self.attribut02) + "\n"
          return chaine

      def action01(self, aValeurParametrage01: type2, aValeurParametrage02: type3) -> None:
          """Description de l'action01.
              
          Args:
              aValeurParametrage01: Description de aValeurParametrage01.
              aValeurParametrage02: Description de aValeurParametrage02.
          """
          print(str(self.attribut01) + " action01 avec les paramètres " + str(aValeurParametrage01) + ", " + str(aValeurParametrage02))
  ```
