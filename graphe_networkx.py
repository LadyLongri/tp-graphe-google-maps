import networkx as nx
import matplotlib.pyplot as plt

print("Import réussi")

# Création du graphe orienté
G = nx.DiGraph()

print("Graphe créé")

# Ajout des sommets (arrêts)
stops = [
    "Rond-Point Victoire, Kinshasa",
    "Avenue Victoire, Kinshasa",
    "Place des Évolués, Kinshasa",
    "Boulevard du 30 Juin, Kinshasa",
    "Avenue de la Justice, Kinshasa",
    "Gare Centrale, Kinshasa"
]

G.add_nodes_from(stops)

# Ajout des arcs (sens de déplacement)
G.add_edge("Rond-Point Victoire, Kinshasa", "Avenue Victoire, Kinshasa")
G.add_edge("Avenue Victoire, Kinshasa", "Place des Évolués, Kinshasa")
G.add_edge("Place des Évolués, Kinshasa", "Boulevard du 30 Juin, Kinshasa")
G.add_edge("Boulevard du 30 Juin, Kinshasa", "Avenue de la Justice, Kinshasa")
G.add_edge("Avenue de la Justice, Kinshasa", "Gare Centrale, Kinshasa")

# Dessin du graphe
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2500, arrows=True, arrowstyle='->', arrowsize=20)
plt.title("Graphe orienté : Kinshasa - Victoire → Gare Centrale")
plt.savefig("graphe_orienté.png")  # Sauvegarde en image
print("Graphe sauvegardé dans 'graphe_orienté.png'")
plt.show()  # Essaie d'afficher quand même
