import networkx as nx
from File import *
import matplotlib.pyplot as plt # pour les représentations graphiques


def chercher_bfs(laby:nx.Graph, source:int=None, destination:int=None) -> list:
    # Liste des sommets
    nodes = list(laby.nodes())

    # Valeurs par défaut
    if source is None:
        source = nodes[0]
    if destination is None:
        destination = nodes[-1]
    dico_chemin = degres_separation(laby, source)
    chemin = backtrack(laby, dico_chemin, source, destination)[::-1]
    itineraire = chemin_vers_itineraire(chemin)
    return itineraire
      
def chemin_vers_itineraire(chemin):
    itineraire = []
    for i in range(len(chemin)-1):
        itineraire.append((chemin[i], chemin[i+1]))
    return itineraire
                   
def degres_separation(laby, membre1):
    f = File()
    visités = {membre1 : 0}
    f.enfiler(membre1)
    while not f.vide():
        tete = f.defiler()
        dist_tete = visités[tete]
        for ami in  laby.neighbors(tete):
            if ami not in visités:
                visités[ami] = dist_tete + 1
                f.enfiler(ami)
    return visités

def backtrack(laby, dico, source, destination):
    chemin = [destination]
    niveau = dico[destination]
    sommet_courant = destination
    while niveau != dico[source]:
        nouveau_sommet = cherche_voisin_plus_proche(sommet_courant, laby, dico, niveau-1)
        if nouveau_sommet is None:
            return None
        chemin.append(nouveau_sommet)
        niveau -= 1
        sommet_courant =nouveau_sommet
    return chemin

def cherche_voisin_plus_proche(sommet_courant, laby, dico, niveau):
    for sommet in dico.keys():
        if dico[sommet] == niveau:
            if sommet in laby.neighbors(sommet_courant):
                return sommet
    return None


def arêtes_du_chemin(path):
    """Construit la liste des arêtes à partir d'un chemin (liste de sommets)."""
    edges = []
    for i in range(len(path) - 1):
        edges.append((path[i], path[i+1]))
    return edges


if __name__ == "__main__":
    dico = {'A':0, 'B':1, 'C':1, 'D':2, 'E':2, 'G':2, 'H':3}
    Labyrinthe = nx.Graph()
    aretes = [('A', 'C'), ('C', 'D'), ('A', 'B'), ('B', 'E'), ('B', 'G'), ('G', 'H')]
    Labyrinthe.add_edges_from(aretes)
    chemin = chercher_bfs(Labyrinthe, 'A', 'H')
    print(chemin)
    
    
    plt.clf()
    nx.draw(Labyrinthe, with_labels=True)
    plt.show()