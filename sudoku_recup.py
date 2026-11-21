import random 
grille = []

for t in range(9):
    grille.append([0] * 9)

def remplir(grille):
    for a in range(9):
        for j in range(9):

            if  grille[a][j] == 0:
                valeur = [1,2,3,4,5,6,7,8,9]
                random.shuffle(valeur)
                for nombre in valeur :
                        doublon = False

                        for p in range(9):
                         for k in range(9):
                           if grille [p][j] == nombre or grille [a][k]== nombre :
                              doublon = True

                        debutligne = ((a )// 3) * 3
                        debutcolonne = ((j ) // 3) * 3
                        for q in range( debutligne, debutligne + 3 ):
                         for w in range ( debutcolonne ,debutcolonne + 3):
                           if grille[q][w] == nombre:
                              doublon = True

                        if doublon == False:
                           grille [a][j] = nombre
                       
                           if remplir(grille):
                               return True
                        
                           grille[a][j] = 0
                return False

                     
    return True

remplir(grille)

for z in range(30):      
    op = random.randint(0,8)
    po = random.randint(0,8)
    grille[op][po] = 0



while True :
    print("+-------+-------+-------+")

    for i in range(9):
        print("|", end=" ")

        for j in range(9):
            print(grille[i][j], end=" ")

            if (j + 1) % 3 == 0:
                print("|", end=" ")

        print()

        if (i + 1) % 3 == 0:
            print("+-------+-------+-------+")
    rep = 0
    
    case = True
    for t in range(9) :
        for y in range(9) :
            if grille[t][y] == 0:
                    case = False
    if case == True :
            rep = input("vous penser avoir gagne ? ")

    
    if rep == "oui":
       victoire = True 
       doublon = False
       for x in range(9) :
        for z in range (9) :
         nombres = grille[x][z]
         for i in range(9):
          if (nombres == grille[x][i] and i != z) or (nombres == grille[i][z] and i != x) :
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
             
       if victoire == False :
          print("perdu")
       else : 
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
    

         
    debut_ligne = ((ligne - 1 )// 3) * 3
    debut_colonne = ((colonne - 1) // 3) * 3
    for l in range(debut_ligne , debut_ligne + 3):
      for c in range(debut_colonne , debut_colonne + 3):
        if grille[l][c] == nombres:
            doublon = True


    if doublon == False:
       grille[ligne - 1][colonne - 1] = nombres
    else:
        print("cette valeur  est fausse")




 
   
