import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --- CLASIFICACIÓN ---
media_clasif = pd.read_csv("media_clasificacion.csv", header=None)
media_clasif = media_clasif.dropna().set_index(0)[1]

metricas_clasif = ["accuracy", "precision", "recall", "f1"]
knn_vals = [media_clasif[f"knn_{m}"] for m in metricas_clasif]
rf_vals = [media_clasif[f"rf_{m}"] for m in metricas_clasif]

x = np.arange(len(metricas_clasif))
width = 0.35

plt.figure(figsize=(10, 6))
plt.bar(x - width/2, knn_vals, width, label='k-NN', color='skyblue')
plt.bar(x + width/2, rf_vals, width, label='Random Forest', color='lightgreen')
plt.ylabel("Valor promedio")
plt.title("Comparación de métricas promedio - Clasificación")
plt.xticks(x, [m.capitalize() for m in metricas_clasif])
plt.ylim(0, 1)
plt.legend()
plt.tight_layout()
plt.savefig("grafico_metricas_clasificacion_comparado.png")
plt.show()

# --- CLUSTERING ---
media_cluster = pd.read_csv("media_clustering.csv", header=None)
media_cluster = media_cluster.dropna().set_index(0)[1]

metricas_cluster = ["ari", "nmi"]
kmeans_vals = [media_cluster["ari_kmeans"], media_cluster["nmi_kmeans"]]
agglo_vals = [media_cluster["ari_agglo"], media_cluster["nmi_agglo"]]

x = np.arange(len(metricas_cluster))

plt.figure(figsize=(8, 5))
plt.bar(x - width/2, kmeans_vals, width, label='K-Means', color='orange')
plt.bar(x + width/2, agglo_vals, width, label='Jerárquico', color='purple')
plt.ylabel("Valor promedio")
plt.title("Comparación de métricas promedio - Clustering")
plt.xticks(x, [m.upper() for m in metricas_cluster])
plt.ylim(0, 1)
plt.legend()
plt.tight_layout()
plt.savefig("grafico_metricas_clustering_comparado.png")
plt.show()
