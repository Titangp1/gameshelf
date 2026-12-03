<div align="center">

<h1>GameShelf · Ma bibliothèque de jeux vidéo</h1>

<p><b>Mon projet du cours « Backend et base de données » (Guardia Cybersecurity School, GCS1).</b><br>
Une application web en Python (Flask) qui enregistre une bibliothèque de jeux vidéo dans une base de données SQLite.</p>

<p>
<a href="https://titangp1.github.io/gameshelf/"><img src="https://img.shields.io/badge/Voir_le_site-7c3aed?style=flat-square&logo=githubpages&logoColor=white" alt="Voir le site"></a>
<img src="https://img.shields.io/badge/Python-Flask-1f2937?style=flat-square&logo=flask&logoColor=white" alt="Python et Flask">
<img src="https://img.shields.io/badge/base_de_données-SQLite-1f2937?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
<img src="https://img.shields.io/badge/exercices-1_à_5_sur_11-2f6b47?style=flat-square" alt="Exercices 1 à 5 sur 11">
</p>

<sub>Réalisé par <b>Titan_gp1</b></sub>

</div>

## Sommaire

- [En bref](#en-bref)
- [Avancement des exercices](#avancement-des-exercices)
- [Lancer le projet](#lancer-le-projet)
- [Exercice 1 · Créer la base](#exercice-1--créer-la-base)
- [Exercice 2 · Ajouter des données](#exercice-2--ajouter-des-données)
- [Exercice 3 · Lire, rechercher et trier](#exercice-3--lire-rechercher-et-trier)
- [Exercice 4 (bonus) · Recherches avancées](#exercice-4-bonus--recherches-avancées)
- [Exercice 5 · Modifier et supprimer](#exercice-5--modifier-et-supprimer)
- [Comment le front, le back et la base sont reliés](#comment-le-front-le-back-et-la-base-sont-reliés)
- [Le site en ligne (GitHub Pages)](#le-site-en-ligne-github-pages)
- [Organisation du code](#organisation-du-code)

## En bref

- **C'est quoi ?** Une webapp pour créer et partager sa bibliothèque de jeux vidéo : ajouter des jeux, les renseigner, les rechercher, les modifier, les supprimer et afficher son Top 5.
- **Pourquoi une base de données ?** Une variable Python disparaît quand le programme s'arrête. Une base de données garde les jeux enregistrés sur le disque, même après la fermeture du site.
- **Comment ?** Le serveur Flask crée lui-même la base `gameshelf` et ses tables avec le module `sqlite3` de Python : rien n'est créé à la main.
- **Où le voir ?** En ligne sur <https://titangp1.github.io/gameshelf/> (version en lecture seule, voir [plus bas](#le-site-en-ligne-github-pages)), ou en entier en lançant le serveur sur son ordinateur.
- **À la fin du projet**, un autre étudiant doit pouvoir récupérer l'application, la lancer et tester son fonctionnement.

## Avancement des exercices

| Exercice | Sujet | État |
|:--|:--|:--|
| 1 | Créer la base `gameshelf` et les tables `utilisateurs` et `jeux` | Fait |
| 2 | Ajouter des données avec `INSERT INTO` | Fait |
| 3 | Lire, rechercher et trier (`SELECT`, `WHERE`, `ORDER BY`) | Fait |
| 4 | Recherches avancées (bonus) | Fait |
| 5 | Modifier et supprimer (`UPDATE`, `DELETE`) | Fait |
| 6 | Relier Flask à la base (`GET /api/jeux`) | À faire |
| 7 | Ajouter un jeu depuis le site | À faire |
| 8 | Modifier et supprimer depuis le site | À faire |
| 9 | Rechercher, filtrer et relier les données | À faire |
| 10 | Le Top 5 | À faire |
| 11 | Comprendre les jointures (`JOIN`) | À faire |

## Lancer le projet

Il faut Python et Flask (Windows, PowerShell) :

```powershell
pip install flask
cd "chemin\vers\gameshelf"
python app.py
```

Puis ouvrir <http://127.0.0.1:5000>. Au premier lancement, la base `instance/gameshelf.sqlite` est créée automatiquement avec ses tables et les données de l'exercice 2.

Pour voir le contenu de la base dans VS Code : l'extension **SQLite Viewer**, puis ouvrir `instance/gameshelf.sqlite`.

## Exercice 1 · Créer la base

La fonction `creer_tables()` de `app.py` crée deux tables reliées entre elles :

**`utilisateurs`** : un identifiant unique (`id`, clé primaire) et un `pseudo`.

**`jeux`** : un identifiant unique, le titre, l'année de sortie, le genre, la plateforme, le développeur, la note personnelle (sur 100), la note de la communauté, le statut (à faire, en cours, fini), l'adresse de la jaquette et `utilisateur_id`, l'identifiant de son propriétaire.

```sql
FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id)
```

Cette **clé étrangère** relie chaque jeu à l'utilisateur à qui il appartient. `CREATE TABLE IF NOT EXISTS` permet de relancer le programme sans erreur quand les tables existent déjà.

## Exercice 2 · Ajouter des données

La fonction `ajouter_donnees()` ajoute « en dur » mon pseudo dans `utilisateurs` et cinq jeux dans `jeux`, tous reliés à mon compte (`utilisateur_id = 1`) :

| Jeu | Année | Genre | Note | Statut |
|:--|:--|:--|--:|:--|
| Elden Ring | 2022 | RPG | 96 | Fini |
| Minecraft | 2011 | Sandbox | 85 | En cours |
| Hollow Knight | 2017 | Metroidvania | 94 | Fini |
| Baldur's Gate 3 | 2023 | RPG | 90 | En cours |
| Portal 2 | 2011 | Réflexion | 100 | Fini |

`INSERT OR IGNORE` avec un `id` fixe évite les doublons : si le jeu existe déjà, la ligne est ignorée au lieu d'être ajoutée une nouvelle fois à chaque lancement. L'exercice 7 permettra d'ajouter des jeux directement depuis le site.

## Exercice 3 · Lire, rechercher et trier

Chaque requête a sa route dans `app.py`, et la page d'accueil a un bouton pour chacune (voir [Comment le front, le back et la base sont reliés](#comment-le-front-le-back-et-la-base-sont-reliés)).

| Demande | Requête SQL | Route |
|:--|:--|:--|
| 1. Tous les jeux | `SELECT * FROM jeux` | `/api/jeux` |
| 2. Uniquement les titres | `SELECT titre FROM jeux` | `/api/jeux/titres` |
| 3. Les titres et les années | `SELECT titre, annee FROM jeux` | `/api/jeux/titres-annees` |
| 4. Les jeux sortis après 2020 | `SELECT * FROM jeux WHERE annee > 2020` | `/api/jeux/apres-2020` |
| 5. Uniquement les RPG | `SELECT * FROM jeux WHERE genre = 'RPG'` | `/api/jeux/rpg` |
| 6. Les jeux notés 90 ou plus | `SELECT * FROM jeux WHERE note_perso >= 90` | `/api/jeux/note-90` |
| 7. Du mieux noté au moins bien noté | `SELECT * FROM jeux ORDER BY note_perso DESC` | `/api/jeux/classement` |
| 8. Les trois jeux les mieux notés | `SELECT * FROM jeux ORDER BY note_perso DESC LIMIT 3` | `/api/jeux/top-3` |

`WHERE` filtre les lignes, `ORDER BY ... DESC` trie de la plus grande à la plus petite valeur (`ASC` pour l'inverse), et `LIMIT 3` ne garde que les trois premières.

## Exercice 4 (bonus) · Recherches avancées

Même principe que l'exercice 3 : une route par requête, avec un bouton sur la page d'accueil. Ces requêtes combinent plusieurs conditions.

| Demande | Requête SQL | Route |
|:--|:--|:--|
| 1. Les RPG sortis après 2015 | `SELECT * FROM jeux WHERE genre = 'RPG' AND annee > 2015` | `/api/jeux/rpg-apres-2015` |
| 2. Notés au moins 8 et terminés | `SELECT * FROM jeux WHERE note_perso >= 80 AND statut = 'Fini'` | `/api/jeux/bien-notes-finis` |
| 3. Sortis entre 2010 et 2020 | `SELECT * FROM jeux WHERE annee BETWEEN 2010 AND 2020` | `/api/jeux/2010-2020` |
| 4. Du plus récent au plus ancien | `SELECT * FROM jeux ORDER BY annee DESC` | `/api/jeux/par-annee` |

`AND` impose que les deux conditions soient vraies en même temps, et `BETWEEN 2010 AND 2020` inclut les deux bornes. Les notes de ma base sont sur 100 : « au moins 8 » sur 10 devient donc `note_perso >= 80`, et le statut « Terminé » s'appelle `'Fini'` dans ma table.

## Exercice 5 · Modifier et supprimer

Les requêtes sont dans [`exercice5.sql`](exercice5.sql) (le fichier à rendre), et la fonction `modifier_donnees()` de `app.py` les exécute au lancement :

```sql
UPDATE jeux SET note_perso = 95 WHERE id = 4;   -- Baldur's Gate 3 passe de 90 à 95
DELETE FROM jeux WHERE id = 2;                  -- Minecraft est retiré de la bibliothèque
```

**Le `WHERE` est indispensable** : sans lui, `UPDATE` modifierait la note de tous les jeux et `DELETE` viderait toute la table. On peut d'abord vérifier la condition avec un `SELECT * FROM jeux WHERE id = 4;`. Après les modifications, la bibliothèque compte quatre jeux (bouton « Tous les jeux »).

## Comment le front, le back et la base sont reliés

Un clic sur un bouton de la page déclenche tout le chemin :

1. **Front** (`static/script.js`) : le bouton connaît sa route (`data-route="/api/jeux/top-3"`). JavaScript l'appelle avec `fetch()`.
2. **Back** (`app.py`) : Flask reçoit la demande sur la route et appelle `lire()` avec la requête SQL.
3. **Base** (SQLite) : `lire()` exécute la requête, récupère les lignes (`fetchall`) et les transforme en dictionnaires.
4. **Back** : la route renvoie ces lignes en **JSON** avec `jsonify`.
5. **Front** : JavaScript lit le JSON (`response.json()`) et construit le tableau des résultats sur la page, sans la recharger.

```text
Bouton ──fetch()──▶ Flask /api/jeux/... ──SQL──▶ gameshelf.sqlite
Tableau ◀──JSON──── jsonify(...) ◀──lignes────┘
```

On peut aussi ouvrir une route directement dans le navigateur, par exemple <http://127.0.0.1:5000/api/jeux/top-3>, pour voir le JSON brut.

## Le site en ligne (GitHub Pages)

GitHub Pages n'héberge que des fichiers statiques : il ne peut pas faire tourner Python, Flask ni SQLite. Le script `exporter.py` prépare donc une version en ligne dans le dossier `docs/` :

1. il copie la page et le dossier `static/` ;
2. il appelle chaque route `/api/...` de Flask et enregistre sa réponse dans un fichier JSON (`docs/api/jeux/top-3.json`, etc.).

`script.js` demande d'abord la route au serveur Flask, et s'il n'y en a pas (sur GitHub Pages), il lit le fichier JSON. Le site en ligne montre donc la bibliothèque telle qu'elle était au dernier export : on peut tout consulter, mais les ajouts et modifications depuis le site (exercices 7 et 8) ne fonctionnent qu'en local.

**Mettre à jour le site en ligne** après une modification :

```powershell
python exporter.py
git add .
git commit -m "Mise à jour du site"
git push
```

GitHub Pages publie le dossier `docs/` de la branche `main` (Settings › Pages).

## Organisation du code

```text
gameshelf/
├── app.py               serveur Flask : création des tables, données, requêtes et routes API (JSON)
├── config.py            chemin de la base de données (classe Config)
├── exercice5.sql        requêtes UPDATE et DELETE de l'exercice 5
├── exporter.py          génère la version GitHub Pages dans docs/
├── templates/
│   └── index.html       page d'accueil : boutons et tableau des résultats
├── static/
│   ├── style.css        apparence du site
│   └── script.js        appelle les routes avec fetch() et affiche les jeux en cartes
├── docs/                version statique publiée sur GitHub Pages (générée par exporter.py)
└── instance/            base gameshelf.sqlite (créée au lancement, non versionnée)
```
