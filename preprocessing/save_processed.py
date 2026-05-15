df.to_csv("Datos_preprocesados.csv", index=False, encoding="utf-8")
df[["texto_procesado", "Departamento"]].to_csv(
    "dataset_para_modelo.csv", index=False, encoding="utf-8"
)

with open("tokens_para_modelo.txt", "w", encoding="utf-8") as f:
    for tokens in df["tokens"]:
        f.write(" ".join(tokens) + "\n")

print("✅ Datos procesados y guardados.")
