### sudoku
## C’est quoi un sudoku ?

Le sudoku 9x9 est un tableau de 9x9. On a des tableaux de 3x3 et dedans, il y a des numéros de 1 à 9 sans répétition.
## À quoi ça me sert de coder un sudoku ?
À apprendre les bases pour parcourir un tableau, la logique, organiser un projet GitHub, se servir de Git aussi et pour 42. 

 
##   réalisé :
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
## a faire 
. Retirer des nombres pour créer un puzzle avec une solution unique.
. Détecter quand le joueur gagne.
. Gérer les erreurs, la défaite éventuelle et la correction.
. Permettre au joueur de quitter ou de recommencer une partie.
. Tester l'ensemble du programme et finaliser ton projet GitHub.
  ## Logique
  on defini remplir qui appelle grille pour pouvoir l'utiliser dedans ensuite on parcour le tableaux 
  a pour les ligne j pour les colonne
   puis une condition qui dit tant que grille ya un 0 bah tu parcoure les nombre de 1 a 9 puis on annonce que doublon = false qui veut ya pas de doublon  puis on parcoure avec  for les ligne et les colonne de la case pour verifier quel mets u nombre bon pui un condition
    qui compare les nombre  et si la conditio est vrai bah doublon = true
    ensuite pour dire pas recommancer a chaque fois sur le meme bloc 3x3 on utilise la divition entiere
     puis on parcoure 3ligne 
     3colonne
     une condition qui compare encore  nombre 
     un condition qui compare si boublon = a false pour plaser le nombre dans la case 
      et une autre condition  pour dire la grille est erminer on concerve le nombre
      puis les return false true sert a dire sa  a rater puis recommence et le true dit tout est bon arrete toi
       et remplir grille pour afficher la grille
