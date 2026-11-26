import random

TAILLE = 9
BLOC = 3
TROU = TAILLE - 1
NB_TROUS = 30
grille = []

for t in range(TAILLE):
    grille.append([0] * TAILLE)

def ligne_verif(grille,ligne ,colonne ,nombres):
           for k in range(TAILLE):
              if (nombres == grille[k][colonne] and k != ligne) or (nombres == grille[ligne][k] and k != colonne ):
                  return True
           return False

def verif_bloc(grille,ligne,colonne,nombres) :
                debut_ligne = (ligne // BLOC) * BLOC
                debut_colonne = (colonne // BLOC) * BLOC
                for n in range(debut_ligne, debut_ligne + BLOC):
                    for m in range(debut_colonne, debut_colonne + BLOC):
                        if nombres == grille[n][m] and (n != ligne or m != colonne):
                            return True
                return False
def creation_trous(grille,TROU,NB_TROUS):
    for z in range(NB_TROUS):
       op = random.randint(0, TROU)
       po = random.randint(0, TROU)
       grille[op][po] = 0





def placement(grille):
    for a in range(TAILLE):
        for j in range(TAILLE):
            if grille[a][j] == 0:
                valeur = list(range(1 ,TAILLE + 1))
                random.shuffle(valeur)
                for nombres in valeur:
                        if not ligne_verif(grille, a, j, nombres) and not verif_bloc(grille, a, j, nombres):
                           grille[a][j] = nombres
                           if placement(grille):
                              return True

                           grille[a][j] = 0
                return False
    return True


placement(grille)

creation_trous(grille, TROU, NB_TROUS)

while True:

        rep = 0

    case = True
    for t in range(9):
        for y in range(9):
            if grille[t][y] == 0:
                case = False
    if case == True:
        rep = input("vous penser avoir gagne ? ")

    if rep == "oui":
        victoire = True
        doublon = False
        for x in range(9):
            for z in range(9):
                nombres = grille[x][z]
                for i in range(9):
                    if (nombres == grille[x][i] and i != z) or (nombres == grille[i][z] and i != x ):
                        doublon = True
                debut_ligne = (x // 3) * 3
                debut_colonne = (z // 3) * 3
                for n in range(debut_ligne, debut_ligne + 3):
                    for m in range(debut_colonne, debut_colonne + 3):
                        if nombres == grille[n][m] and (n != x or m != z):
                            doublon = True

                    if nombres == 0:
                        victoire = False

                    if doublon == True:
                        victoire = False

        if victoire == False:
            print("perdu")
        else:
            print("win")

    ligne = int(input("Quelle ligne ? "))
    colonne = int(input("Quelle colonne ? "))
    nombres = int(input("Quel nombre ? "))

    if not (1 <= ligne <= 9):
        print("ligne faux")
        continue
    if not (1 <= colonne <= 9):
        print("colonne faux")
        continue

    if not (1 <= nombres <= 9):
        print("non nombres")
        continue

    doublon = False
    for i in range(9):
        if grille[ligne - 1][i] == nombres or grille[i][colonne - 1] == nombres:
            doublon = True

    debut_ligne = ((ligne - 1) // 3) * 3
    debut_colonne = ((colonne - 1) // 3) * 3
    for l in range(debut_ligne, debut_ligne + 3):
        for c in range(debut_colonne, debut_colonne + 3):
            if grille[l][c] == nombres:
                doublon = True

    if doublon == False:
        grille[ligne - 1][colonne - 1] = nombres
    else:
        print("cette valeur  est fausse")
