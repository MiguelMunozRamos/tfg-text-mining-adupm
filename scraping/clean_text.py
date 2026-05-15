def clean_text(text):
    text = re.sub(r'^(Título|Autor/es|Director/es|Palabras Clave Informales|Escuela|Departamento|Resumen):', '', text, flags=re.IGNORECASE)
    return text.strip()