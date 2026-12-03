-- Exercice 5 : modifier et supprimer

-- 1. Modifier la note d'un jeu : Baldur's Gate 3 (id 4) passe de 90 à 95
UPDATE jeux
SET note_perso = 95
WHERE id = 4;

-- 2. Supprimer un jeu de la bibliothèque : Minecraft (id 2)
DELETE FROM jeux
WHERE id = 2;

-- 3. Toujours vérifier le WHERE avant de lancer la requête :
--    sans WHERE, UPDATE modifie TOUS les jeux et DELETE vide TOUTE la table.
--    On peut d'abord tester la condition avec un SELECT :
SELECT * FROM jeux WHERE id = 4;
SELECT * FROM jeux WHERE id = 2;

-- 4. La bibliothèque après les modifications
SELECT * FROM jeux;
