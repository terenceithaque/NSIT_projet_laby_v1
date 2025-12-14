#importation des bibliothèques
import networkx as nx
import matplotlib.pyplot as plt

def afficher_labyrinthe(graphe, colonnes, lignes,itineraire1,itineraire2):
    pos = {}
    for n in graphe.nodes():
        i = n % colonnes
        j = lignes - 1 - (n // colonnes) 
        pos[n] = (i, j)
        
    plt.figure(figsize=(colonnes, lignes))
    
    nx.draw_networkx_nodes(
        graphe, 
        pos, 
        node_color='skyblue', 
        node_size=500, 
        alpha=0.9,
        label='Nœuds'
    )
    #les sommets
    
    nx.draw_networkx_edges(
        graphe, 
        pos, 
        edge_color='black', 
        width=3, 
        alpha=0.7,
        label='Arêtes'
    )

    arêtes = graphe.edges()
    couleurs_arêtes = []
    largeurs_arêtes = []

    for e in arêtes:
        if (e in itineraire1 or (e[1], e[0]) in itineraire1) and (e in itineraire2 or (e[1], e[0]) in itineraire2):
            couleurs_arêtes.append("green")  # Couleur de l'itinéraire 1
            largeurs_arêtes.append(3)      # Épaisseur des arêtes de l'itinéraire 1
        elif e in itineraire1 or (e[1], e[0]) in itineraire1:
            couleurs_arêtes.append("red")  # Couleur de l'itinéraire 1
            largeurs_arêtes.append(3)      # Épaisseur des arêtes de l'itinéraire 1
        elif e in itineraire2 or (e[1], e[0]) in itineraire2:
            couleurs_arêtes.append("blue")  # Couleur de l'itinéraire 2
            largeurs_arêtes.append(3)       # Épaisseur des arêtes de l'itinéraire 2
        else:
            couleurs_arêtes.append("black")  # Couleur de l'itinéraire 2
            largeurs_arêtes.append(3)       # Épaisseur des arêtes de l'itinéraire 2
            
    nx.draw_networkx_edges(
        graphe, 
        pos, 
        edge_color=couleurs_arêtes, 
        width=largeurs_arêtes, 
        alpha=0.7,
        label='Arêtes'
    )
            
            
    nx.draw_networkx_labels(
        graphe, 
        pos, 
        font_size=10, 
        font_family='sans-serif'
    )
    #étiquette des noeuds
    
    plt.title("Visualisation du Labyrinthe ")
    plt.axis('off')
    plt.show() 
   

    

if __name__ == "__main__":
    # Création du labyrinthe de test
    aretes = [(0, 1), (0, 4), (1, 0), (1, 5), (2, 6), (3, 7), (4, 0), (4, 5), (5, 1) , \
     (5, 4), (5, 6), (5, 9), (6, 2), (6, 5), (6, 7), (6, 10), (7, 3), (7, 6), (8, 9),\
     (9, 5), (9, 8), (9, 10), (10, 6), (10, 9), (10, 11), (11, 10)]
    colonnes = 4
    lignes = 3
    nb_sommets = colonnes * lignes
    noeuds = list(range(nb_sommets))
    Labyrinthe = nx.Graph()
    Labyrinthe.add_nodes_from(noeuds)
    Labyrinthe.add_edges_from(aretes)
    itineraire1=[(0,4),(4,5),(5,6),(6,10),(10,11)]
    itineraire2=[(3,7),(7,6),(6,10),(10,11)]



    # Lance le test de la fonction afficher_labyrinthe()
    afficher_labyrinthe(Labyrinthe, colonnes, lignes,itineraire1,itineraire2)


