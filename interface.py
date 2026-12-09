import pygame
from sudokul2 import (
    TAILLE,
    BLOC,
    nouvelle_partie,
    ligne_verif,
    verif_bloc,
    victoire,
    defaite,
)

pygame.init()

TAILLE_GRILLE_MAX = 540
TAILLE_CASE = TAILLE_GRILLE_MAX // TAILLE
TAILLE_GRILLE = TAILLE_CASE * TAILLE

MARGE = 20
ESPACE_HAUT = 50
ESPACE_BAS = 70
GRILLE_X = MARGE
GRILLE_Y = MARGE + ESPACE_HAUT
COULEUR_FOND = (20, 20, 20)
COULEUR_LIGNE = (80, 80, 80)
COULEUR_BLOC = (220, 220, 220)
COULEUR_CHIFFRE = (240, 240, 240)
TAILLE_POLICE = TAILLE_CASE // 2
COULEUR_SELECTION = (56, 91, 133)
COULEUR_ERREUR = (133, 56, 56)
LARGEUR_BOUTON = 160
HAUTEUR_BOUTON = 40
COULEUR_START = (40, 92, 67)

LARGEUR = TAILLE_GRILLE + MARGE * 2

HAUTEUR = LARGEUR + ESPACE_HAUT + ESPACE_BAS
BOUTON_Y = GRILLE_Y + TAILLE_GRILLE + MARGE
COULEUR_STOP = COULEUR_ERREUR
BOUTON_STOP = pygame.Rect(
    GRILLE_X + TAILLE_GRILLE - LARGEUR_BOUTON, BOUTON_Y, LARGEUR_BOUTON, HAUTEUR_BOUTON
)

BOUTON_START = pygame.Rect(GRILLE_X, BOUTON_Y, LARGEUR_BOUTON, HAUTEUR_BOUTON)
BOUTON_RESTART = pygame.Rect(
    LARGEUR // 2 - LARGEUR_BOUTON // 2, BOUTON_Y, LARGEUR_BOUTON, HAUTEUR_BOUTON
)
screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
font = pygame.font.Font(None, TAILLE_POLICE)

clock = pygame.time.Clock()
jeu_actif = True
grille, protection, solution = nouvelle_partie()
erreurs = 0
resultat = None


def dessiner_boutons():
    texte = font.render("START", True, COULEUR_CHIFFRE)
    rect = texte.get_rect(center=BOUTON_START.center)

    pygame.draw.rect(screen, COULEUR_START, BOUTON_START)
    screen.blit(texte, rect)

    texte = font.render("STOP", True, COULEUR_CHIFFRE)
    rect = texte.get_rect(center=BOUTON_STOP.center)

    pygame.draw.rect(screen, COULEUR_ERREUR, BOUTON_STOP)
    screen.blit(texte, rect)

    texte = font.render("RESTART", True, COULEUR_CHIFFRE)
    rect = texte.get_rect(center=BOUTON_RESTART.center)

    pygame.draw.rect(screen, COULEUR_SELECTION, BOUTON_RESTART)
    screen.blit(texte, rect)


def dessiner_chiffres():
    for ligne in range(TAILLE):
        for colonne in range(TAILLE):
            nombre = grille[ligne][colonne]
            if nombre != 0:
                texte = font.render(str(nombre), True, COULEUR_CHIFFRE)
                x = GRILLE_X + colonne * TAILLE_CASE + TAILLE_CASE // 2
                y = GRILLE_Y + ligne * TAILLE_CASE + TAILLE_CASE // 2
                rect = texte.get_rect(center=(x, y))
                screen.blit(texte, rect)


def dessiner_grille():
    for i in range(TAILLE + 1):
        decalage = i * TAILLE_CASE

        if i % BLOC == 0:
            couleur = COULEUR_BLOC
            epaisseur = 3
        else:
            couleur = COULEUR_LIGNE
            epaisseur = 1

        pygame.draw.line(
            screen,
            couleur,
            (GRILLE_X + decalage, GRILLE_Y),
            (GRILLE_X + decalage, GRILLE_Y + TAILLE_GRILLE),
            epaisseur,
        )
        pygame.draw.line(
            screen,
            couleur,
            (GRILLE_X, GRILLE_Y + decalage),
            (GRILLE_X + TAILLE_GRILLE, GRILLE_Y + decalage),
            epaisseur,
        )


def gerer_souris(event, selection):
    x, y = event.pos

    colonne = (x - GRILLE_X) // TAILLE_CASE
    ligne = (y - GRILLE_Y) // TAILLE_CASE

    if 0 <= ligne < TAILLE and 0 <= colonne < TAILLE:
        return (ligne, colonne)

    return selection


def gerer_clavier(event, selection):
    if selection is not None:
        ligne, colonne = selection
        position = ligne * TAILLE + colonne
        if protection[position] == 1:
            if event.unicode.isdigit():
                nombre = int(event.unicode)
                if 1 <= nombre <= TAILLE:
                    grille[ligne][colonne] = nombre
                    if not ligne_verif(
                        grille, ligne, colonne, nombre
                    ) and not verif_bloc(grille, ligne, colonne, nombre):
                        return False
                    else:
                        return True
            if event.key == pygame.K_BACKSPACE:
                grille[ligne][colonne] = 0


def dessiner_selection(erreurr):
    if selection is not None:
        ligne, colonne = selection
        x = GRILLE_X + colonne * TAILLE_CASE
        y = GRILLE_Y + ligne * TAILLE_CASE

        if erreur:
            couleur = COULEUR_ERREUR
        else:
            couleur = COULEUR_SELECTION

        pygame.draw.rect(screen, couleur, (x, y, TAILLE_CASE, TAILLE_CASE))


def dessiner_resultat(resultat):
    if resultat is not None:
        couleur = COULEUR_START if resultat == "GAGNÉ" else COULEUR_ERREUR
        texte = font.render(resultat, True, couleur)
        rect = texte.get_rect(center=(LARGEUR // 2, HAUTEUR // 2))
        screen.blit(texte, rect)


partie_active = False
selection = None
erreur = False
while jeu_actif:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeu_actif = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            selection = gerer_souris(event, selection)

            if BOUTON_START.collidepoint(event.pos):
                partie_active = True
            if BOUTON_RESTART.collidepoint(event.pos):
                grille, protection, solution = nouvelle_partie()
                erreurs = 0
                erreur = False
                resultat = None
                selection = None
                partie_active = True

            if BOUTON_STOP.collidepoint(event.pos):
                partie_active = False

        if event.type == pygame.KEYDOWN and partie_active and resultat is None:
            erreur = gerer_clavier(event, selection)

            if erreur:
                erreurs += 1

            if defaite(erreurs):
                resultat = "PERDU"

            elif victoire(grille):
                resultat = "GAGNÉ"

    screen.fill(COULEUR_FOND)

    if partie_active:
        dessiner_selection(erreur)
        dessiner_grille()
        dessiner_chiffres()

    dessiner_boutons()
    dessiner_resultat(resultat)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
