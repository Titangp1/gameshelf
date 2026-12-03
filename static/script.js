const boutons = document.querySelectorAll("button[data-route]");
const grille = document.getElementById("resultats");
const titre = document.getElementById("titre-resultats");

async function afficher(bouton) {
    const route = bouton.dataset.route;

    // On demande d'abord au serveur Flask. Sur GitHub Pages il n'y a pas de Flask :
    // on lit alors le fichier JSON créé par exporter.py.
    let response = await fetch(route);
    if (!response.ok) {
        response = await fetch("." + route + ".json");
    }
    const jeux = await response.json();

    boutons.forEach((b) => b.classList.remove("actif"));
    bouton.classList.add("actif");
    titre.textContent = bouton.textContent + " (" + jeux.length + ")";
    grille.innerHTML = "";

    if (jeux.length === 0) {
        grille.innerHTML = "<p class='vide'>Aucun jeu trouvé.</p>";
        return;
    }

    jeux.forEach((jeu) => {
        const carte = document.createElement("article");
        carte.className = "carte";

        const nom = document.createElement("h3");
        nom.textContent = jeu.titre;
        carte.append(nom);

        if (jeu.note_perso != null) {
            const note = document.createElement("span");
            note.className = "note";
            note.textContent = jeu.note_perso + " / 100";
            carte.append(note);
        }

        const infos = document.createElement("div");
        infos.className = "infos";
        [jeu.annee, jeu.genre, jeu.plateforme, jeu.developpeur, jeu.statut].forEach((valeur) => {
            if (valeur != null) {
                const info = document.createElement("span");
                info.textContent = valeur;
                infos.append(info);
            }
        });
        carte.append(infos);

        grille.append(carte);
    });
}

boutons.forEach((bouton) => {
    bouton.addEventListener("click", () => afficher(bouton));
});

// Au chargement, on affiche toute la bibliothèque
afficher(boutons[0]);
