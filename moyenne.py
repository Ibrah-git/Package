
def calculer_moyennes(promo): 

    """ Cette fonction prend en entrée une liste de dictionnaires représentant les étudiants d'une promotion
    , où chaque dictionnaire contient le nom de l'étudiant et une liste de ses notes
    . La fonction retourne un dictionnaire où les clés sont les noms des étudiants 
    et les valeurs sont leurs moyennes arrondies à deux décimales.""" 

    resultat={}

    for etudiant in promo:
        """ On suppose que chaque dictionnaire a les clés 'nom' et 'notes' """
        nom=etudiant["nom"]
        notes=etudiant['notes']
        ### Calcule de la moyenne des notes
        moyenne=sum(notes)/len(notes)
        ### On se doit d'arrondir le resultat
        moyen_arondi=round(moyenne,2)

        resultat["nom"]=moyen_arondi
        return resultat 
print(calculer_moyennes(promo_ia))