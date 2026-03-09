L1=[1,2,3,4,5]
L2=[10,11,12,13,14] 

def fusion(list1,list2): 
    """Cette fonction prend en entrée deux listes de nombres entiers et retourne une nouvelle liste qui contient les éléments impaires de la première liste et les éléments paires de la deuxième liste.
    Exemple :
L1=[1,2,3,4,5]
L2=[10,11,12,13,14]"""
    result_list=[]
    for i in list1: 
        if i % 2==1:# Il ne s'agit pas forcement de printer le i 
            result_list.append(i)# Il suffisait tout simplement de l'ajouter a result_list=[] 
    for j in list2: 
        if j % 2 == 0: 
            result_list.append(j) 
    return result_list# Sans le return le resultat va pas s'afficher 
print ("The result are :",fusion(L1,L2))