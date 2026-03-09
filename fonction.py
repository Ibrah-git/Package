
def multiplicate_or_add(n1,n2): 

    """ Returne le produit si n1*n2 est > 1000 sinon la somme de n1 & n2  """
    product=n1*n2
    if product <=1000: 
        return product 
    else : 
        return n1+n2 
    
    """ Exemple avec 20 & 40 et 10 & 90 """

resultat=multiplicate_or_add(20,40)
print("Le resultat est:",resultat)
resultat=multiplicate_or_add(10,90)
print("Le resultat est:",resultat)  

def calculation(a,b):
    """Return la somme et la soustraction"""
    somme = a+b
    subs = a-b 
    return somme,subs  
""" Les exemples avec les chiffres 40 et 10 """
resultat=calculation(40,10)
print (resultat)


def argu(a,b):
    sql=a*b 
    
    ### Mise en place de la 2ème fonction 
    def addition(a,b):
        return a+b
        ### Addition 
    add=addition(a,b)
    return add + 5 

resultat=argu(10,5)
print(resultat) 
