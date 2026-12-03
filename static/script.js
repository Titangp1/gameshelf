async function afficherJeux() {
    const response = await fetch("/api/jeux");
    const jeux = await response.json();

    const conteneur = document.getElementById("jeux");
    conteneur.innerHTML = "";

    jeux.forEach((jeu) => {
        const carte = document.createElement("div");
        carte.className = "carte";

        carte.innerHTML =
            "<h3>" + jeu.titre + "</h3>" +
            "<p>" + jeu.annee + " · " + jeu.genre + "</p>" +
            "<p>Note : " + jeu.note + " / 100</p>";

        conteneur.append(carte);
    });
}

async function ajouterJeu() {
    const jeu = {
        titre: document.getElementById("titre").value,
        annee: document.getElementById("annee").value,
        genre: document.getElementById("genre").value,
        note: document.getElementById("note").value
    };

    const response = await fetch("/api/jeux", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(jeu)
    });
    const resultat = await response.json();

    document.getElementById("message").textContent = resultat.message;
    afficherJeux();
}

document.getElementById("bouton").addEventListener("click", ajouterJeu);

afficherJeux();
