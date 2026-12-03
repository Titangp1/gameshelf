async function afficherJeux() {
    const response = await fetch("/api/jeux");
    const jeux = await response.json();

    const conteneur = document.getElementById("jeux");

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

afficherJeux();
