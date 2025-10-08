sudoku = [[3,0,0,1,0,0,0,0,9],
         [0,2,0,0,7,0,3,0,0],
         [7,9,0,0,0,6,0,0,0],
         [0,0,0,0,0,5,0,1,0],
         [5,0,0,0,0,9,8,2,0],
         [0,0,0,0,8,0,0,0,4],
         [0,0,0,7,4,0,2,0,0],
         [0,0,3,0,6,1,0,4,0],
         [0,0,4,5,0,0,0,0,7]]
def afficheGrille(grille):
    trait="  ------------------------------------"
    n=len(grille[0])
    for i in range(n):
        if i%3==0 :
            print(trait)
        ligne=""
        for j in range(n):
            if grille[i][j]!=0:
                c=str(grille[i][j])
            else:
                c=' '
            if j%3==0:
                ligne+=" | " + c
            else:
                ligne+="   " + c
        print(ligne+" |")
    print(trait)
    
def ligne(grille,n_ligne):
    '''Retourne la liste des chiffres de 1 à 9 qui apparaissent sur la ligne n_ligne de grille
    : param grille: (list) une grille de sudoku
    : param n_ligne : (int) numéro de la ligne de grille
    : return: (list) les chiffres présents dans la ligne n_ligne de grille
    >>> ligne(sudoku,0)
    [1, 7, 8]
    '''
    n=len(sudoku[n_ligne])
    l=[]
    for i in range(n):
        if grille[n_ligne][i]>0:
            l.append(grille[n_ligne][i])
    return l

def colonne(grille,n_colonne):
    '''Retourne la liste des chiffres de 1 à 9 qui apparaissent sur la colonne n_colonne de grille
    : param grille: (list) une grille de sudoku
    : param n_colonne : (int) numéro de la colonne de grille
    : return: (list) les chiffres présents dans la colonne n_colonne de grille
    >>> colonne(sudoku,3)
    [6, 9, 3, 8]
    '''
    l=[]
    for i in range(9):
        if grille[i][n_colonne]>0:
            l.append(grille[i][n_colonne])
    return l

def bloc(grille,n_ligne,n_colonne):
    '''Retourne la liste des chiffres de 1 à 9 qui apparaissent dans le bloc 3x3 de la case (n_ligne, n_colonne) de grille
    : param grille: (list) une grille de sudoku
    : param n_ligne : (int) numéro de la ligne de grille
    : param n_colonne : (int) numéro de la colonne de grille
    : return: (list) les chiffres présents dans le bloc 3x3 de la case (n_ligne, n_colonne) de grille
    >>> bloc(sudoku,3,4)
    [6, 9, 1, 5, 8]
    '''
    l=[]
    lig=(n_ligne//3)*3
    col=(n_colonne//3)*3
    for i in range(3):
        if grille[lig][col]>0:
            l.append(grille[lig][col])
        col+=1
    lig+=1
    col=col-3
    for i in range(3):
        if grille[lig][col]>0:
            l.append(grille[lig][col])
        col+=1
    lig+=1
    col=col-3
    for i in range(3):
        if grille[lig][col]>0:
            l.append(grille[lig][col])
        col+=1
    return l

def possibles(grille,n_ligne,n_colonne):
    '''Retourne la liste des chiffres de 1 à 9 que l'on peut écrire dans la case de la ligne n_ligne 
       et de la colonne n_colonne de grille
    : param grille: (list) une grille de sudoku
    : param n_ligne : (int) numéro de la ligne de grille
    : param n_colonne : (int) numéro de la colonne de grille
    : return: (list) chiffre(s) possible(s) à la case de la ligne n_ligne et de la colonne n_colonne de grille
    >>> possibles(sudoku,0,0)
    [2, 3, 4, 6, 9]
    '''
    l_possible=[]
    l_present=ligne(grille,n_ligne)+colonne(grille,n_colonne)+bloc(grille,n_ligne,n_colonne)
    for n in range(1,10):
        if not(n in l_present):
            l_possible.append(n)
    return l_possible

def suivante(i,j):
    '''Retourne les coordonnées de la case suivante de la case (i,j)
    : param i: (int) numéro de la ligne
    : param j : (int) numéro de la colonne
    : return: (tuple) coordonnées de la case suivante de la case (i,j)
    >>> suivante(0,0)
    (0, 1)
    >>> suivante(0,8)
    (1, 0)
    >>> suivante(4,5)
    (4, 6)
    >>> suivante(8,8)
    (9, 0)
    '''
    if j==8:
        i+=1
        j=0
    else:
        j+=1
    return i,j

def solve(grille,i,j):
    if i == 9:
        return True # on a fini de balayer la grille
    elif grille[i][j] > 0: # Chiffre déjà placé ou trouvé
        i,j = suivante(i,j) # on passe à la case suivante
        return solve(grille,i,j) # on résoud la solution de la case suivante

    for k in possibles(grille,i,j): # parmis les chiffres possibles
        grille[i][j] = k # on en prend un
        a,b = suivante(i,j) # on passe à la case suivante
        if solve(grille,a,b): # si la résolution est possible
            return True
    grille[i][j] = 0
    return False
resultat=solve(sudoku,0,0)
afficheGrille(sudoku)