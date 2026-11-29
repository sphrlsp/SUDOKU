### sudoku

## C’est quoi un sudoku ?

Le sudoku 9x9 est un tableau de 9x9. On a des tableaux de 3x3 et dedans, il y a des numéros de 1 à 9 sans répétition.

## À quoi ça me sert de coder un sudoku ?

À apprendre les bases pour parcourir un tableau, la logique, organiser un projet GitHub, se servir de Git aussi et pour 42.

## sudoku :

```mermaid
graph TD
    A[Génération de grille] --> B[Création des trous]
    A --> V[Fonction de vérification]
    C[Placement du joueur] --> V
    D[Victoire / Défaite] --> V
    V --> E[Vérifier ligne]
    V --> F[Vérifier colonne]
    V --> G[Vérifier bloc]
```
