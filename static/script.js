const boutons = document.querySelectorAll("button[data-route]");
const tableau = document.getElementById("resultats");
const titre = document.getElementById("titre-resultats");

boutons.forEach((bouton) => {
    bouton.addEventListener("click", async () => {
        const response = await fetch(bouton.dataset.route);
        const jeux = await response.json();

        titre.textContent = bouton.textContent + " (" + jeux.length + ")";
        tableau.innerHTML = "";

        if (jeux.length === 0) {
            tableau.innerHTML = "<tr><td>Aucun jeu trouvé.</td></tr>";
            return;
        }

        const colonnes = Object.keys(jeux[0]);

        const entete = document.createElement("tr");
        colonnes.forEach((colonne) => {
            const th = document.createElement("th");
            th.textContent = colonne;
            entete.append(th);
        });
        tableau.append(entete);

        jeux.forEach((jeu) => {
            const ligne = document.createElement("tr");
            colonnes.forEach((colonne) => {
                const td = document.createElement("td");
                td.textContent = jeu[colonne] ?? "";
                ligne.append(td);
            });
            tableau.append(ligne);
        });
    });
});
