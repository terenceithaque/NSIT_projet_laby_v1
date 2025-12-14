# Importation de tous les modules créés par les différents groupes
from creation_laby import *
from recherche_dfs import *
from recherche_bfs import *
from affichage_laby import *

# Définition des paramètres du labyrinthe (dimensions)
nombre_colonnes = 8
nombre_lignes = 6

# Génération du labyrinthe
laby = creer_labyrinthe(nombre_colonnes, nombre_lignes, 40)

# Résolution selon les deux algorithmes de parcours de graphe
itineraire1 = chercher_dfs(laby)
print(itineraire1)
itineraire2 = chercher_bfs(laby)
print(itineraire2)

# Affichage du résultat
afficher_labyrinthe(laby, nombre_colonnes, nombre_lignes , itineraire1, itineraire2)