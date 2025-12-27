import networkx as nx
import matplotlib
matplotlib.use('TkAgg')  # Utiliser Tkinter pour la GUI
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk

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

# Interface graphique
class GraphApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graphe Orienté - Kinshasa Directions")
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Titre
        title_label = ttk.Label(main_frame, text="Graphe des Directions à Kinshasa", font=("Arial", 16))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Boutons
        ttk.Button(main_frame, text="Afficher Graphe", command=self.show_graph).grid(row=1, column=0, pady=5)
        ttk.Button(main_frame, text="Chemin par Distance", command=self.show_shortest_distance).grid(row=1, column=1, pady=5)
        ttk.Button(main_frame, text="Chemin par Durée", command=self.show_shortest_duration).grid(row=2, column=0, pady=5)
        ttk.Button(main_frame, text="Quitter", command=root.quit).grid(row=2, column=1, pady=5)
        
        # Zone de texte pour résultats
        self.result_text = tk.Text(main_frame, height=10, width=50)
        self.result_text.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Canvas pour le graphe
        self.figure = plt.Figure(figsize=(8, 6))
        self.canvas = FigureCanvasTkAgg(self.figure, master=main_frame)
        self.canvas.get_tk_widget().grid(row=4, column=0, columnspan=2)
        
        # Graphe initial
        self.draw_graph()
    
    def draw_graph(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        pos = nx.spring_layout(G)
        nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2500, arrows=True, arrowstyle='->', arrowsize=20, ax=ax)
        
        # Labels des arcs
        edge_labels = {(u, v): f"{d['distance']} km\n{d['duration']} min" for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8, ax=ax)
        
        ax.set_title("Graphe orienté pondéré : Kinshasa - Victoire → Gare Centrale")
        self.canvas.draw()
    
    def show_graph(self):
        self.draw_graph()
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "Graphe affiché.\n\nPlus court chemin par distance :\n" + str(shortest_path_dist) + f"\nDistance totale : {total_dist} km\n\nPlus court chemin par durée :\n" + str(shortest_path_dur) + f"\nDurée totale : {total_dur} min")
    
    def show_shortest_distance(self):
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"Chemin le plus court par distance :\n{shortest_path_dist}\n\nDistance totale : {total_dist} km")
    
    def show_shortest_duration(self):
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"Chemin le plus court par durée :\n{shortest_path_dur}\n\nDurée totale : {total_dur} min")

# Lancer l'application
if __name__ == "__main__":
    root = tk.Tk()
    app = GraphApp(root)
    root.mainloop()
