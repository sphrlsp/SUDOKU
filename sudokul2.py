import random


TAILLE = 9
BLOC = 3
TROU = TAILLE - 1
NB_TROUS = 30


def ligne_verif(grille, ligne, colonne, nombres):
    for k in range(TAILLE):
        if (nombres == grille[k][colonne] and k != ligne) or (
            nombres == grille[ligne][k] and k != colonne
        ):
            return True
    return False


def verif_bloc(grille, ligne, colonne, nombres):
    debut_ligne = (ligne // BLOC) * BLOC
    debut_colonne = (colonne // BLOC) * BLOC
    for n in range(debut_ligne, debut_ligne + BLOC):
        for m in range(debut_colonne, debut_colonne + BLOC):
            if nombres == grille[n][m] and (n != ligne or m != colonne):
                return True
    return False


def creation_trous(grille, TROU, NB_TROUS, protection):
    for z in range(NB_TROUS):
        op = random.randint(0, TROU)
        po = random.randint(0, TROU)
        grille[op][po] = 0
        position = op * TAILLE + po
        protection[position] = 1


def placement(grille, position):
    ligne = position // TAILLE
    colonne = position % TAILLE
    if position == TAILLE * TAILLE:
        return True
    if grille[ligne][colonne] == 0:
        valeur = list(range(1, TAILLE + 1))
        random.shuffle(valeur)
        for nombres in valeur:
            if not ligne_verif(grille, ligne, colonne, nombres) and not verif_bloc(
                grille, ligne, colonne, nombres
            ):
                grille[ligne][colonne] = nombres
                if placement(grille, position + 1):
                    return True

                grille[ligne][colonne] = 0

        return False


def nouvelle_partie():
    grille = [[0] * TAILLE for _ in range(TAILLE)]
    protection = bytearray(TAILLE * TAILLE)

    placement(grille, 0)
    creation_trous(grille, TROU, NB_TROUS, protection)

    return grille, protection
