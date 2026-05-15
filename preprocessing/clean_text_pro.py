stop_words = set(stopwords.words('spanish'))
stemmer = SnowballStemmer("spanish")

def limpiar_texto(texto):
    texto = texto.lower()
    texto = unidecode.unidecode(texto)  # Elimina tildes y ñ
    texto = texto.translate(str.maketrans('', '', string.punctuation + string.digits))
    tokens = word_tokenize(texto)
    tokens = [t for t in tokens if t not in stop_words and t.isalpha() and len(t) > 2]
    tokens = [stemmer.stem(t) for t in tokens]
    return tokens

df["tokens"] = df["Resumen"].apply(limpiar_texto)
df["texto_procesado"] = df["tokens"].apply(lambda x: " ".join(x))
