import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from modelo_clasificacion import ejecutar_modelos_clasificacion
from modelo_clustering import ejecutar_modelos_clustering
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

N_ITERACIONES = 10

resultados_clasificacion = []
resultados_clustering = []

acumulador_knn_real = []
acumulador_knn_pred = []
acumulador_rf_real = []
acumulador_rf_pred = []

for i in range(N_ITERACIONES):
    print(f"\n📊 Iteración {i+1}")

    # --- Clasificación ---
    resultado = ejecutar_modelos_clasificacion(iteracion=i+1)
    resultados_clasificacion.append({k: v for k, v in resultado.items() if not k.startswith("y_")})

    acumulador_knn_real.extend(resultado["y_test"])
    acumulador_knn_pred.extend(resultado["y_pred_knn"])
    acumulador_rf_real.extend(resultado["y_test"])
    acumulador_rf_pred.extend(resultado["y_pred_rf"])

    # --- Clustering ---
    resultado_clustering = ejecutar_modelos_clustering()
    resultados_clustering.append(resultado_clustering)

    # ——— EJEMPLOS CUALITATIVOS —————————————
    # En la última iteración, extraemos 5 ejemplos de clustering jerárquico
    if i == N_ITERACIONES - 1:
        # cargamos el CSV con departamento original y texto procesado
        df_data = pd.read_csv("Datos_preprocesados.csv")

        # Reconstruimos vectorización y clustering jerárquico
        X = df_data["texto_procesado"]
        X_vect = TfidfVectorizer(stop_words='english', max_features=5000).fit_transform(X)
        agglo = AgglomerativeClustering(n_clusters=len(df_data["Departamento"].unique()))
        clusters = agglo.fit_predict(X_vect.toarray())
        df_data["cluster_jerarquico"] = clusters

        # Muestreamos 5 filas con departamento original y clúster
        ejemplos = df_data[["Departamento", "cluster_jerarquico"]].sample(5, random_state=42)
        ejemplos.to_csv("ejemplos_clustering.csv", index=False, encoding="utf-8")
        print("\n📋 Ejemplos de clustering jerárquico:")
        print(ejemplos.to_string(index=False))
    # ——————————————————————————————————————————

# --- Guardar métricas ---
df_clasificacion = pd.DataFrame(resultados_clasificacion)
df_clustering   = pd.DataFrame(resultados_clustering)

df_clasificacion.to_csv("resultados_clasificacion.csv", index=False)
df_clustering.to_csv("resultados_clustering.csv", index=False)
df_clasificacion.mean().to_csv("media_clasificacion.csv")
df_clustering.mean().to_csv("media_clustering.csv")

# --- Generar matrices de confusión promedio con etiquetas numéricas ---
df_map = pd.read_csv("departamento_id_map.csv", index_col="ID")
dept_to_num = {v: k for k, v in df_map["Departamento"].to_dict().items()}
labels = list(df_map.index)

acumulador_knn_real_num = [dept_to_num[y] for y in acumulador_knn_real]
acumulador_knn_pred_num = [dept_to_num[y] for y in acumulador_knn_pred]
acumulador_rf_real_num  = [dept_to_num[y] for y in acumulador_rf_real]
acumulador_rf_pred_num  = [dept_to_num[y] for y in acumulador_rf_pred]

# --- MATRIZ PROMEDIO k-NN ---
cm_knn_total = confusion_matrix(acumulador_knn_real_num, acumulador_knn_pred_num, labels=labels)
disp_knn = ConfusionMatrixDisplay(confusion_matrix=cm_knn_total, display_labels=labels)
disp_knn.plot(xticks_rotation=90, cmap='Blues')
fig = plt.gcf()
fig.set_figwidth(12); fig.set_figheight(10)
plt.title("Matriz de Confusión Promedio - k-NN")
plt.tight_layout()
plt.savefig("matriz_knn_promedio.png")
plt.close()

# --- MATRIZ PROMEDIO Random Forest ---
cm_rf_total = confusion_matrix(acumulador_rf_real_num, acumulador_rf_pred_num, labels=labels)
disp_rf = ConfusionMatrixDisplay(confusion_matrix=cm_rf_total, display_labels=labels)
disp_rf.plot(xticks_rotation=90, cmap='Greens')
fig = plt.gcf()
fig.set_figwidth(12); fig.set_figheight(10)
plt.title("Matriz de Confusión Promedio - Random Forest")
plt.tight_layout()
plt.savefig("matriz_rf_promedio.png")
plt.close()

print("\n✅ Experimentos completados. Matrices y resultados guardados.")
