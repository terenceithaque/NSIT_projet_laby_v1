import random
import networkx as nx
import matplotlib.pyplot as plt

def creer_labyrinthe(largeur, hauteur, diff):
    """create a maze
    """
    laby = nx.Graph()
    arete = list()
    
    for y in range(hauteur):
        for x in range(largeur):
            node = y * largeur + x
            laby.add_node(node, visited=False)

    stack = [(0, 0)]
    start_node = 0
    laby.nodes[start_node]["visited"] = True

    while stack:
        x, y = stack[-1]
        node = y * largeur + x


        neighbors = []
        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            ni = x + dx
            nj = y + dy
            if 0 <= ni < largeur and 0 <= nj < hauteur:
                neighbor = nj * largeur + ni
                if not laby.nodes[neighbor]["visited"]:
                    neighbors.append((ni, nj))

        if neighbors:
            ni, nj = random.choice(neighbors)
            new_node = nj * largeur + ni
            laby.add_edge(node, new_node)
            laby.nodes[new_node]["visited"] = True
            stack.append((ni, nj))
        else:
            stack.pop()
    murs = []
    for noeud in laby.nodes:
        x = noeud % largeur
        y = noeud // largeur
        voisins = []
        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            ni = x + dx
            nj = y + dy
            if 0 <= ni < largeur and 0 <= nj < hauteur:
                neighbor = nj * largeur + ni
                voisins.append(neighbor)
        for voisin in voisins:
            if (noeud, voisin) not in laby.edges:
                if (voisin, noeud) not in murs:
                    murs.append((noeud, voisin))
                    
    nombre_murs_apres = len(murs) - diff * len(murs) // 100
    while len(murs) > nombre_murs_apres:
        mur = random.choice(murs)
        laby.add_edge(mur[0], mur[1])
        murs.remove(mur)  
        
    return laby

if __name__ == "__main__":
    largeur =  8
    hauteur = 7    
    laby = creer_labyrinthe(largeur, hauteur, 50)
    pos = {node: (node % largeur, -(node // largeur)) for node in laby.nodes()}
    nx.draw(laby, pos, with_labels=True, node_size=600, node_color='lightblue')
    plt.show()
