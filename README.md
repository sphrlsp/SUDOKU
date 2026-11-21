### sudoku
## C’est quoi un sudoku ?

Le sudoku 9x9 est un tableau de 9x9. On a des tableaux de 3x3 et dedans, il y a des numéros de 1 à 9 sans répétition.
## À quoi ça me sert de coder un sudoku ?
À apprendre les bases pour parcourir un tableau, la logique, organiser un projet GitHub, se servir de Git aussi et pour 42. 

 
##  sudoku :
1. Création d'une grille 9×9 contenant 81 cases.
2. Affichage de la grille dans le terminal.
3. Séparation des blocs 3×3 avec le modulo.
4. Utilisation de deux boucles for pour parcourir les lignes et les colonnes.
5. Utilisation de input pour choisir une ligne, une colonne et un nombre.
6. Modification d'une case avec les coordonnées choisies.
7. Utilisation de while True pour entrer plusieurs nombres sans relancer le programme.
8. Conservation de la grille entre les saisies grâce à son initialisation en dehors de la boucle.
9. Premiers essais de vérification des nombres incorrects avec if.
10. Terminer la vérification des saisies : refuser les nombres et coordonnées invalides.
11. Empêcher le joueur de placer deux fois le même nombre sur une ligne.
12. Vérifier les répétitions dans les colonnes.
13. Vérifier les répétitions dans les blocs 3×3.
14. Empêcher de modifier les nombres donnés au départ.
15. Créer un algorithme qui génère une grille Sudoku valide. 
16. Retirer des nombres pour créer un puzzle avec une solution unique.
17. Détecter quand le joueur gagne.
18. l
19. Permettre au joueur de quitter ou de recommencer une partie.
20. Tester l'ensemble du programme et finaliser ton projet GitHub.



Tableau on parcourt le tableau, on vérifie s'il y a des zéros, on mélange les nombres. On récupère le nombre, on vérifie si le nombre est valide pour vérifier si le nombre est valide on parcourt encore le tableau. Puis on met une condition qui compare le nombre au sudoku, aux règles du sudoku. Du coup il cherche s'il y a un doublon dans les lignes et colonnes. Ensuite il fait la même chose pour le bloc 3x3. Dans le bloc 3x3, il y a une division entière. Et la division entière c'est pour qu'il puisse faire 3 par 3 genre pas il fait que un bloc mais il avance. Genre c'est pour dire où est case. Voilà. Et après on a, bah il parcourt le tableau mais cette fois que des trois. Après il y a une condition qui compare pour trouver un doublon. Après une autre condition qui dit de placer le nombre s'il n'y a pas de doublon. Et une autre condition Et ensuite une condition qui se rappelle elle-même pour pouvoir continuer, pour pouvoir retourner en arrière s'il y a un problème. S'il y a et après elle remet à zéro, genre où elle, pour que le nombre qu'elle a modifié ça soit bon pouvoir mieux recommencer. Ensuite on a arrêté en phase. C'est pour annoncer si la condition est remplie ou pas. Non, ça return false, c'est pour dire que la condition c'est pour dire qu'il y a un doublon. C'est pour annoncer en tout cas qu'il y a un doublon Et return true aussi Ensuite, on a l'algo qui permet de faire des trous on lui fait parcourir le tableau trente fois et il doit choisir entre zéro et zéro pour placer. J'arrive à parcourir et placer des zéros trente fois, voilà. Après il y a un while true pour que ça reste affiché et que on n'est pas obligé de relancer le programme. Ensuite on a l'affichage, on a print voilà fort pour pouvoir répéter, éviter les répétitions à la main. End pour retourner à la ligne. Et voilà, ça se répète Et le mot jlo aussi sert à séparer les blocs de trois fois trois. Ensuite on a un algo qui dit que pour savoir si on a gagné ou pas on a répété égal zéro, c'est pour donner valeur à rep au début pour pas que ça plante. Et notre condition pour faire apparaître la question c'est il faut que toutes les cases soient remplies avec au moins un nombre et pas de zéro. Du coup on lui fait parcourir le tableau avec les deux for. Et après on a le if qui compare les cases avec zéro. Et après si cette condition est faite, bah case est égale false. Du coup bah c'est pas bon vu qu'il y a encore des zéros. Et si case est égale true, bah ça affiche la question. Et après on a la question et si il répond oui, bah victoire est égale true au départ puis doublon est égal false. Ça fait une autre vérification du tableau entier. Bah ça j'ai déjà fait, c'est la même chose juste avec des variables différentes. Ah si, il y a un truc intéressant. On fait parcourir, à un moment il y a un if qui fait end qui dit, qui annonce que, qui dit que i est différent de z. C'est pour pas que la case se compare à elle-même. Ensuite il y a quoi, il y a quoi ? Ouais ça c'est ça. Après à la fin il y a if nombre est égal à zéro, victoire false. Non c'est pas égal, c'est il compare le nombre à zéro pour dire que victoire est égale à false. Si victoire est égale à false, bah là on peut afficher la question. Et c'est la même chose pour doublon. Ça veut dire qu'il va refuser les zéros et il va refuser les doublons. Et après il dit win ou perdu. Et après on a les questions et après on a if note pour les intervalles pour dire que l'utilisateur risque des nombres de 1 à 9. Et après on a encore une vérification
