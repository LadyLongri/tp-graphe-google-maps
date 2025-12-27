import networkx as nx
import matplotlib
matplotlib.use('Agg')  # Backend non-interactif
import matplotlib.pyplot as plt

# Création du graphe orienté
G = nx.DiGraph()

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

# Ajout des arcs (sens de déplacement) avec poids
G.add_edge("Rond-Point Victoire, Kinshasa", "Avenue Victoire, Kinshasa", distance=1.2, duration=4)
G.add_edge("Avenue Victoire, Kinshasa", "Place des Évolués, Kinshasa", distance=2.0, duration=7)
G.add_edge("Place des Évolués, Kinshasa", "Boulevard du 30 Juin, Kinshasa", distance=1.5, duration=5)
G.add_edge("Boulevard du 30 Juin, Kinshasa", "Avenue de la Justice, Kinshasa", distance=3.0, duration=10)
G.add_edge("Avenue de la Justice, Kinshasa", "Gare Centrale, Kinshasa", distance=2.5, duration=8)

# Calcul du plus court chemin par distance
shortest_path_dist = nx.shortest_path(G, source="Rond-Point Victoire, Kinshasa", target="Gare Centrale, Kinshasa", weight="distance")
total_dist = nx.shortest_path_length(G, source="Rond-Point Victoire, Kinshasa", target="Gare Centrale, Kinshasa", weight="distance")

# Calcul du plus court chemin par durée
shortest_path_dur = nx.shortest_path(G, source="Rond-Point Victoire, Kinshasa", target="Gare Centrale, Kinshasa", weight="duration")
total_dur = nx.shortest_path_length(G, source="Rond-Point Victoire, Kinshasa", target="Gare Centrale, Kinshasa", weight="duration")

print("Plus court chemin par distance :", shortest_path_dist)
print(f"Distance totale : {total_dist} km")
print("Plus court chemin par durée :", shortest_path_dur)
print(f"Durée totale : {total_dur} min")

try:
    # Dessin du graphe
    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2500, arrows=True, arrowstyle='->', arrowsize=20)

    # Affichage des poids sur les arcs (distance en km)
    edge_labels = {(u, v): f"{d['distance']} km\n{d['duration']} min" for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8)

    plt.title("Graphe orienté pondéré : Kinshasa - Victoire → Gare Centrale (avec arrêts supplémentaires)")
    plt.savefig("graphe_orienté.png")  # Sauvegarde en image
    print("Graphe sauvegardé dans 'graphe_orienté.png'")
except Exception as e:
    print(f"Erreur lors du dessin : {e}")

plt.show()  # Essaie d'afficher quand même
