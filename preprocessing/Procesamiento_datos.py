import re
import string
import unidecode
import pandas as pd
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer

# --- 1. Lectura del archivo de datos crudos ---
with open("Datos_raw.txt", "r", encoding="utf-8") as f:
    raw_data = f.read()

records = raw_data.split("=" * 80)
records = [rec.strip() for rec in records if rec.strip()]

# --- 2. Extracción estructurada de campos mediante expresiones regulares ---
pattern = re.compile(
    r"Enlace:\s*(?P<Enlace>.+?)\n"
    r"Título:\s*(?P<Título>.+?)\n"
    r"Autores:\s*(?P<Autores>.+?)\n"
    r"Director/es:\s*(?P<Director>.+?)\n"
    r"Palabras Clave:\s*(?P<Palabras_Clave>.+?)\n"
    r"Escuela:\s*(?P<Escuela>.+?)\n"
    r"Departamento:\s*(?P<Departamento>.+?)\n"
    r"Resumen:\s*(?P<Resumen>.+)",
    re.DOTALL
)

data = []
for rec in records:
    m = pattern.search(rec)
    if m:
        data.append(m.groupdict())

df = pd.DataFrame(data)

# --- 3. Preprocesamiento del texto de los resúmenes ---
stop_words = set(stopwords.words('spanish'))
stemmer = SnowballStemmer("spanish")

def limpiar_texto(texto: str) -> list:
    texto = texto.lower()
    texto = unidecode.unidecode(texto)  # elimina tildes y ñ
    texto = texto.translate(str.maketrans('', '', string.punctuation + string.digits))
    tokens = word_tokenize(texto)
    tokens = [t for t in tokens if t not in stop_words and t.isalpha() and len(t) > 2]
    tokens = [stemmer.stem(t) for t in tokens]
    return tokens

df["tokens"] = df["Resumen"].apply(limpiar_texto)
df["texto_procesado"] = df["tokens"].apply(lambda toks: " ".join(toks))

# --- 4. Agrupación de departamentos en categorías equilibradas ---
def agrupa_dept_equilibrado(dept: str) -> str:
    d = dept.lower()
    # Ingeniería: grandes ramas
    if any(k in d for k in ["informát", "informatic", "comput"]):
        return "Informática"
    if any(k in d for k in ["eléctr", "electr", "telecom"]):
        return "Electrónica y Telecom."
    if any(k in d for k in ["mecán", "mecan"]):
        return "Mecánica"
    if "industrial" in d:
        return "Industrial"
    if "civil" in d:
        return "Civil"
    if "quím" in d or "quim" in d:
        return "Química"
    # Resto de subgrupos basados en frecuencia en “Otros”
    if "arquitect" in d:
        return "Arquitectura"
    if "edificaci" in d:
        return "Edificación"
    if "biolog" in d:
        return "Biología"
    if "matemát" in d or "matematic" in d:
        return "Matemáticas"
    if "bioméd" in d or "biomed" in d or "sanit" in d:
        return "Biomédica"
    # Todo lo demás
    return "Otros"

df["Departamento"] = df["Departamento"].apply(agrupa_dept_equilibrado)

# --- 5. Generación y guardado de archivos procesados ---
df.to_csv("Datos_preprocesados.csv", index=False, encoding="utf-8")
df[["texto_procesado", "Departamento"]].to_csv(
    "dataset_para_modelo.csv", index=False, encoding="utf-8"
)

with open("tokens_para_modelo.txt", "w", encoding="utf-8") as f:
    for tokens in df["tokens"]:
        f.write(" ".join(tokens) + "\n")

# --- 6. Mostrar recuento final por departamento ---
counts = df["Departamento"].value_counts()
print("✅ Datos procesados, agrupados y guardados correctamente.")
print("📊 Recuento de TFGs por Departamento:")
for dept, cnt in counts.items():
    print(f"   {dept}: {cnt}")
