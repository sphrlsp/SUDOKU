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
    trous = 0
    tentatives = 0
    while trous < NB_TROUS and tentatives < 200:
        tentatives += 1
        op = random.randint(0, TROU)
        po = random.randint(0, TROU)
        ac = grille[op][po]
        if ac == 0:
            continue
        grille[op][po] = 0
        if not solution_unique(grille):
            grille[op][po] = ac
            continue

        position = op * TAILLE + po
        protection[position] = 1
        trous += 1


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


def solution_unique(grille):
    compteur = 0

    def backtrack(position):
        nonlocal compteur
        if compteur >= 2:
            return
        if position == TAILLE * TAILLE:
            compteur += 1
            return
        ligne = position // TAILLE
        colonne = position % TAILLE
        if grille[ligne][colonne] != 0:
            backtrack(position + 1)
            return
        for v in range(1, TAILLE + 1):
            if not ligne_verif(grille, ligne, colonne, v) and not verif_bloc(
                grille, ligne, colonne, v
            ):
                grille[ligne][colonne] = v
                backtrack(position + 1)
                grille[ligne][colonne] = 0

                if compteur == 2:
                    return

    backtrack(0)
    return compteur == 1


def nouvelle_partie():
    grille = [[0 for _ in range(TAILLE)] for _ in range(TAILLE)]
    protection = bytearray(TAILLE * TAILLE)

    placement(grille, 0)

    solution = [ligne.copy() for ligne in grille]

    creation_trous(grille, TROU, NB_TROUS, protection)

    return grille, protection, solution


def victoire(grille):
    for ligne in range(TAILLE):
        for colonne in range(TAILLE):
            nombres = grille[ligne][colonne]

            if nombres == 0:
                return False

            if ligne_verif(grille, ligne, colonne, nombres):
                return False

            if verif_bloc(grille, ligne, colonne, nombres):
                return False

    return True


def defaite(erreurs):
    return erreurs >= 4
