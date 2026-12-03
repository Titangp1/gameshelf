<div align="center">

<h1>GameShelf · Ma bibliothèque de jeux vidéo</h1>

<p><b>Mon projet du cours « Backend et base de données » (Guardia Cybersecurity School, GCS1).</b><br>
Une application web en Python (Flask) qui enregistre une bibliothèque de jeux vidéo dans une base de données SQLite.</p>

<p>
<img src="https://img.shields.io/badge/Python-Flask-1f2937?style=flat-square&logo=flask&logoColor=white" alt="Python et Flask">
<img src="https://img.shields.io/badge/base_de_données-SQLite-1f2937?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
<img src="https://img.shields.io/badge/exercices-1_à_7_sur_11-2f6b47?style=flat-square" alt="Exercices 1 à 7 sur 11">
</p>

<sub>Réalisé par <b>Titan_gp1</b></sub>

</div>

## Sommaire

- [En bref](#en-bref)
- [Avancement des exercices](#avancement-des-exercices)
- [Lancer le projet](#lancer-le-projet)
- [Exercice 1 · Créer la base](#exercice-1--créer-la-base)
- [Exercice 2 · Ajouter des données](#exercice-2--ajouter-des-données)
- [Exercices 3 et 4 · Lire, rechercher et trier](#exercices-3-et-4--lire-rechercher-et-trier)
- [Exercice 5 · Modifier et supprimer](#exercice-5--modifier-et-supprimer)
- [Exercice 6 · Relier Flask à la base](#exercice-6--relier-flask-à-la-base)
- [Exercice 7 · Ajouter un jeu depuis le site](#exercice-7--ajouter-un-jeu-depuis-le-site)
- [Organisation du code](#organisation-du-code)

## En bref

- **C'est quoi ?** Une webapp pour créer et partager sa bibliothèque de jeux vidéo.
- **Pourquoi une base de données ?** Une variable Python disparaît quand le programme s'arrête. Une base de données garde les jeux enregistrés sur le disque.
- **Comment ?** Le serveur Flask crée lui-même la base `gameshelf` et ses tables avec le module `sqlite3` de Python.

## Avancement des exercices

| Exercice | Sujet | État |
|:--|:--|:--|
| 1 | Créer la base `gameshelf` et les tables `utilisateurs` et `jeux` | Fait |
| 2 | Ajouter des données avec `INSERT INTO` | Fait |
| 3 | Lire, rechercher et trier (`SELECT`, `WHERE`, `ORDER BY`) | Fait |
| 4 | Recherches avancées (bonus) | Fait |
| 5 | Modifier et supprimer (`UPDATE`, `DELETE`) | Fait |
| 6 | Relier Flask à la base (`GET /api/jeux`) | Fait |
| 7 | Ajouter un jeu depuis le site | Fait |
| 8 | Modifier et supprimer depuis le site | À faire |
| 9 | Rechercher, filtrer et relier les données | À faire |
| 10 | Le Top 5 | À faire |
| 11 | Comprendre les jointures (`JOIN`) | À faire |

## Lancer le projet

```powershell
pip install flask
python app.py
```

Puis ouvrir <http://127.0.0.1:5000>. La base `instance/gameshelf.sqlite` est créée au lancement. Pour voir son contenu dans VS Code : l'extension **SQLite Viewer**.

## Exercice 1 · Créer la base

La fonction `creer_tables()` crée deux tables :

- **`utilisateurs`** : `id` (clé primaire) et `pseudo` ;
- **`jeux`** : `id`, titre, année, genre, plateforme, développeur, note personnelle, note de la communauté, statut, jaquette et `utilisateur_id`.

`FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id)` relie chaque jeu à son propriétaire.

## Exercice 2 · Ajouter des données

La fonction `ajouter_donnees()` ajoute « en dur » mon pseudo et cinq jeux avec `INSERT INTO`. `OR IGNORE` évite d'ajouter les mêmes jeux une nouvelle fois à chaque lancement.

## Exercices 3 et 4 · Lire, rechercher et trier

Chaque requête a sa route dans `app.py`, comme dans la démo du cours : la route exécute la requête et renvoie le résultat avec `return str(datas)`. La page d'accueil a un lien vers chaque route.

| Demande | Requête SQL | Route |
|:--|:--|:--|
| Tous les jeux | `SELECT * FROM jeux` | `/jeux` |
| Uniquement les titres | `SELECT titre FROM jeux` | `/jeux/titres` |
| Les titres et les années | `SELECT titre, annee FROM jeux` | `/jeux/titres-annees` |
| Sortis après 2020 | `SELECT * FROM jeux WHERE annee > 2020` | `/jeux/apres-2020` |
| Uniquement les RPG | `SELECT * FROM jeux WHERE genre = 'RPG'` | `/jeux/rpg` |
| Notés 90 ou plus | `SELECT * FROM jeux WHERE note_perso >= 90` | `/jeux/note-90` |
| Du mieux au moins bien noté | `SELECT * FROM jeux ORDER BY note_perso DESC` | `/jeux/classement` |
| Les trois mieux notés | `SELECT * FROM jeux ORDER BY note_perso DESC LIMIT 3` | `/jeux/top-3` |
| RPG sortis après 2015 (bonus) | `SELECT * FROM jeux WHERE genre = 'RPG' AND annee > 2015` | `/jeux/rpg-apres-2015` |
| Notés 80 ou plus et finis (bonus) | `SELECT * FROM jeux WHERE note_perso >= 80 AND statut = 'Fini'` | `/jeux/bien-notes-finis` |
| Sortis entre 2010 et 2020 (bonus) | `SELECT * FROM jeux WHERE annee BETWEEN 2010 AND 2020` | `/jeux/2010-2020` |
| Du plus récent au plus ancien (bonus) | `SELECT * FROM jeux ORDER BY annee DESC` | `/jeux/par-annee` |

Mes notes sont sur 100 : « au moins 8 » devient donc `>= 80`, et le statut « Terminé » s'appelle `'Fini'` dans ma table.

## Exercice 5 · Modifier et supprimer

Les requêtes sont dans [`exercice5.sql`](exercice5.sql), et la fonction `modifier_donnees()` les exécute :

```sql
UPDATE jeux SET note_perso = 95 WHERE id = 4;   -- Baldur's Gate 3 passe de 90 à 95
DELETE FROM jeux WHERE id = 2;                  -- Minecraft est supprimé
```

Le `WHERE` est indispensable : sans lui, `UPDATE` modifierait tous les jeux et `DELETE` viderait toute la table.

## Exercice 6 · Relier Flask à la base

1. **La route `GET /api/jeux`** (dans `app.py`) lit les jeux dans la base, les range dans une liste (titre, année, genre, note) et la renvoie au format **JSON** avec `jsonify`.
2. **`static/script.js`** récupère ce JSON avec `fetch("/api/jeux")`.
3. Pour chaque jeu, il crée une **carte** et l'ajoute dans la page : les cartes ne sont plus écrites en dur dans le HTML, elles viennent de la base.

## Exercice 7 · Ajouter un jeu depuis le site

La page a un formulaire (titre, année, genre, note) et un bouton « Ajouter à ma bibliothèque ». Au clic :

1. `script.js` récupère les valeurs du formulaire ;
2. il les envoie à Flask avec `fetch("/api/jeux", { method: "POST" })` au format JSON ;
3. la route `POST /api/jeux` récupère le JSON avec `request.get_json()` ;
4. elle enregistre le jeu dans la base avec un `INSERT INTO` ;
5. elle répond `{"message": "Jeu ajouté"}`, affiché sous le formulaire ;
6. la bibliothèque est actualisée (`afficherJeux()`).

Les `?` de la requête SQL reçoivent les valeurs du formulaire : on ne colle jamais directement du texte tapé par l'utilisateur dans une requête SQL.

## Organisation du code

```text
gameshelf/
├── app.py           serveur Flask : tables, données, requêtes et routes
├── config.py        chemin de la base de données
├── exercice5.sql    requêtes de l'exercice 5
├── templates/
│   └── index.html   page d'accueil avec les liens
├── static/
│   ├── style.css    apparence de la page
│   └── script.js    récupère /api/jeux avec fetch() et crée les cartes
└── instance/        base gameshelf.sqlite (créée au lancement, non versionnée)
```
