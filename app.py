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

@monSite.route("/")
def index():
    return render_template("index.html")

monSite.run(debug=True)
