from flask import Flask, render_template, jsonify, request
import sqlite3
import os
from config import Config

monSite = Flask(__name__)
monSite.config.from_object(Config)

os.makedirs(os.path.dirname(monSite.config["DATABASE"]), exist_ok=True)

def get_db():
    return sqlite3.connect(monSite.config["DATABASE"])

def creer_tables():
    db = get_db()
    cursor = db.cursor()
    
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs (
                id INTEGER PRIMARY KEY,
                pseudo VARCHAR(50)
            )
        """)

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS jeux (
                id INTEGER PRIMARY KEY,
                titre VARCHAR(100),
                annee INT,
                genre VARCHAR(50),
                plateforme VARCHAR(50),
                developpeur VARCHAR(100),
                note_perso INT,
                note_communaute INT,
                statut VARCHAR(30),
                jaquette_url TEXT,
                utilisateur_id INTEGER,
                FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id)
            )
        """)

    db.commit()
    db.close()

creer_tables()

def ajouter_donnees():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
            INSERT OR IGNORE INTO utilisateurs (id, pseudo)
            VALUES (1, 'Titan_gp1')
        """)

    cursor.execute("""
            INSERT OR IGNORE INTO jeux (id, titre, annee, genre, plateforme, developpeur, note_perso, statut, utilisateur_id)
            VALUES
                (1, 'Elden Ring', 2022, 'RPG', 'PC', 'FromSoftware', 96, 'Fini', 1),
                (2, 'Minecraft', 2011, 'Sandbox', 'PC', 'Mojang', 85, 'En cours', 1),
                (3, 'Hollow Knight', 2017, 'Metroidvania', 'Switch', 'Team Cherry', 94, 'Fini', 1),
                (4, 'Baldur''s Gate 3', 2023, 'RPG', 'PC', 'Larian Studios', 90, 'En cours', 1),
                (5, 'Portal 2', 2011, 'Réflexion', 'PC', 'Valve', 100, 'Fini', 1)
        """)

    db.commit()
    db.close()

ajouter_donnees()

def modifier_donnees():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
            UPDATE jeux
            SET note_perso = 95
            WHERE id = 4
        """)

    cursor.execute("""
            DELETE FROM jeux
            WHERE id = 2
        """)

    db.commit()
    db.close()

modifier_donnees()

def lire(requete):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(requete)
    datas = cursor.fetchall()
    db.close()
    return datas

@monSite.route("/")
def index():
    return render_template("index.html")

@monSite.route("/jeux")
def tous_les_jeux():
    return str(lire("SELECT * FROM jeux"))

@monSite.route("/jeux/titres")
def titres():
    return str(lire("SELECT titre FROM jeux"))

@monSite.route("/jeux/titres-annees")
def titres_annees():
    return str(lire("SELECT titre, annee FROM jeux"))

@monSite.route("/jeux/apres-2020")
def apres_2020():
    return str(lire("SELECT * FROM jeux WHERE annee > 2020"))

@monSite.route("/jeux/rpg")
def rpg():
    return str(lire("SELECT * FROM jeux WHERE genre = 'RPG'"))

@monSite.route("/jeux/note-90")
def note_90():
    return str(lire("SELECT * FROM jeux WHERE note_perso >= 90"))

@monSite.route("/jeux/classement")
def classement():
    return str(lire("SELECT * FROM jeux ORDER BY note_perso DESC"))

@monSite.route("/jeux/top-3")
def top_3():
    return str(lire("SELECT * FROM jeux ORDER BY note_perso DESC LIMIT 3"))

@monSite.route("/jeux/rpg-apres-2015")
def rpg_apres_2015():
    return str(lire("SELECT * FROM jeux WHERE genre = 'RPG' AND annee > 2015"))

@monSite.route("/jeux/bien-notes-finis")
def bien_notes_finis():
    return str(lire("SELECT * FROM jeux WHERE note_perso >= 80 AND statut = 'Fini'"))

@monSite.route("/jeux/2010-2020")
def entre_2010_2020():
    return str(lire("SELECT * FROM jeux WHERE annee BETWEEN 2010 AND 2020"))

@monSite.route("/jeux/par-annee")
def par_annee():
    return str(lire("SELECT * FROM jeux ORDER BY annee DESC"))

@monSite.route("/api/jeux")
def api_jeux():
    datas = lire("SELECT titre, annee, genre, note_perso FROM jeux")

    jeux = []
    for ligne in datas:
        jeux.append({
            "titre": ligne[0],
            "annee": ligne[1],
            "genre": ligne[2],
            "note": ligne[3]
        })

    return jsonify(jeux)

@monSite.route("/api/jeux", methods=["POST"])
def ajouter_jeu():
    jeu = request.get_json()

    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
            INSERT INTO jeux (titre, annee, genre, note_perso, utilisateur_id)
            VALUES (?, ?, ?, ?, 1)
        """, (jeu["titre"], jeu["annee"], jeu["genre"], jeu["note"]))
    db.commit()
    db.close()

    return jsonify({"message": "Jeu ajouté"})

monSite.run(debug=True)
