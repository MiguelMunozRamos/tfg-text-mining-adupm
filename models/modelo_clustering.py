import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
from sklearn.preprocessing import LabelEncoder

def ejecutar_modelos_clustering():
    dataset = pd.read_csv("dataset_para_modelo.csv")
    X = dataset["texto_procesado"]
    y = dataset["Departamento"]

    vectorizer = TfidfVectorizer(stop_words='english')
    X_tfidf = vectorizer.fit_transform(X)

    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)
    n_clusters = len(set(y_encoded))

    # --- KMeans ---
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    y_kmeans = kmeans.fit_predict(X_tfidf)
    ari_kmeans = adjusted_rand_score(y_encoded, y_kmeans)
    nmi_kmeans = normalized_mutual_info_score(y_encoded, y_kmeans)

    # --- Clustering Jerárquico ---
    agglo = AgglomerativeClustering(n_clusters=n_clusters)
    y_agglo = agglo.fit_predict(X_tfidf.toarray())
    ari_agglo = adjusted_rand_score(y_encoded, y_agglo)
    nmi_agglo = normalized_mutual_info_score(y_encoded, y_agglo)

    return {
        "ari_kmeans": ari_kmeans,
        "nmi_kmeans": nmi_kmeans,
        "ari_agglo": ari_agglo,
        "nmi_agglo": nmi_agglo
    }
