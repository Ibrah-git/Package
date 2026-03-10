# Package Python 

Projet de versionning du code avec un ensemble de fonction dans un package 

## Fonctionnalités prevue 
- Fonction de multiplication ou d'addition 
- Fonction d'addition ou de soustraction 
- Fonction recursuve 

## Fonction de fusion 

Cette fonctionnalité permet de fusionner les differents éléments d'une liste A et d'une liste B pour ne donner qu'une seul list C 
Les éléments peuvent etre tous des chiffres pairs ou impaires 

## Fonction de Calcule des moyennes 

 Cette fonction prend en entrée une liste de dictionnaires représentant les étudiants d'une promotion
    , où chaque dictionnaire contient le nom de l'étudiant et une liste de ses notes
    . La fonction retourne un dictionnaire où les clés sont les noms des étudiants 
    et les valeurs sont leurs moyennes arrondies à deux décimales. 


## Installation
``` bash
 git clone https://github.com/USER/calculatrice-git.git
 cd calculatrice-git
pip install pytest
```

 ## Utilisation

``` python
 from calculatrice import add, subtract, multiply, divide

 print(add(3, 4)) # 7
 print(divide(10, 2)) # 5.0
```

 ## Tests

``` bash
 pytest tests/ -v
```

 ## Structure du projet

 calculatrice-git/
 calculatrice.py # Fonctions principales
 tests/ # Tests unitaires
 .gitignore # Fichiers exclus
 README.md # Documentation 