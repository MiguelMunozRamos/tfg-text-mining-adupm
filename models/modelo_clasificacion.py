import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    ConfusionMatrixDisplay
)
import matplotlib.pyplot as plt

def ejecutar_modelos_clasificacion(iteracion=None):
    df = pd.read_csv("dataset_para_modelo.csv")
    X = df["texto_procesado"]
    y = df["Departamento"]

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=1000)
    X_vect = vectorizer.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(X_vect, y, test_size=0.2)

    # --- k-NN ---
    knn = KNeighborsClassifier(n_neighbors=3)
    knn.fit(X_train, y_train)
    y_pred_knn = knn.predict(X_test)

    # --- Random Forest ---
    rf = RandomForestClassifier(n_estimators=100)
    rf.fit(X_train, y_train)
    y_pred_rf = rf.predict(X_test)

    # --- Guardar matrices de confusión ---
    if iteracion is not None:
        # Crear correspondencia departamento <-> número
        departamentos_unicos = sorted(list(set(y_train.tolist() + y_test.tolist())))
        dept_to_num = {nombre: idx for idx, nombre in enumerate(departamentos_unicos)}
        num_to_dept = {v: k for k, v in dept_to_num.items()}

        # Guardar correspondencia solo en la primera iteración
        if iteracion == 1:
            df_map = pd.DataFrame.from_dict(num_to_dept, orient="index", columns=["Departamento"])
            df_map.index.name = "ID"
            df_map.to_csv("departamento_id_map.csv", encoding="utf-8")

        # Reemplazar etiquetas por números
        y_test_num = [dept_to_num[dep] for dep in y_test]
        y_pred_knn_num = [dept_to_num[dep] for dep in y_pred_knn]
        y_pred_rf_num = [dept_to_num[dep] for dep in y_pred_rf]

        # Matriz k-NN
        disp_knn = ConfusionMatrixDisplay.from_predictions(
            y_test_num, y_pred_knn_num, labels=list(num_to_dept.keys()),
            xticks_rotation=90, cmap='Blues'
        )
        fig = disp_knn.figure_
        fig.set_figwidth(12)
        fig.set_figheight(10)
        plt.title(f"Matriz de Confusión - k-NN (iteración {iteracion})")
        plt.tight_layout()
        plt.savefig(f"matriz_knn_iteracion_{iteracion}.png")
        plt.close()

        # Matriz Random Forest
        disp_rf = ConfusionMatrixDisplay.from_predictions(
            y_test_num, y_pred_rf_num, labels=list(num_to_dept.keys()),
            xticks_rotation=90, cmap='Greens'
        )
        fig = disp_rf.figure_
        fig.set_figwidth(12)
        fig.set_figheight(10)
        plt.title(f"Matriz de Confusión - Random Forest (iteración {iteracion})")
        plt.tight_layout()
        plt.savefig(f"matriz_rf_iteracion_{iteracion}.png")
        plt.close()

    return {
        # k-NN
        "knn_accuracy": accuracy_score(y_test, y_pred_knn),
        "knn_precision": precision_score(y_test, y_pred_knn, average="macro", zero_division=1),
        "knn_recall": recall_score(y_test, y_pred_knn, average="macro", zero_division=1),
        "knn_f1": f1_score(y_test, y_pred_knn, average="macro", zero_division=1),

        # Random Forest
        "rf_accuracy": accuracy_score(y_test, y_pred_rf),
        "rf_precision": precision_score(y_test, y_pred_rf, average="macro", zero_division=1),
        "rf_recall": recall_score(y_test, y_pred_rf, average="macro", zero_division=1),
        "rf_f1": f1_score(y_test, y_pred_rf, average="macro", zero_division=1),

        # Para matriz de confusión promedio
        "y_test": y_test.to_numpy(),
        "y_pred_knn": y_pred_knn,
        "y_pred_rf": y_pred_rf
    }
