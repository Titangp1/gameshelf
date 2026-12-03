from flask import Flask, render_template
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

@monSite.route("/")
def index():
    return render_template("index.html")

monSite.run(debug=True)
