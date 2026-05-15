with open("Datos_raw.txt", "r", encoding="utf-8") as f:
    raw_data = f.read()

records = raw_data.split("=" * 80)
records = [rec.strip() for rec in records if rec.strip() != ""]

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
    match = pattern.search(rec)
    if match:
        data.append(match.groupdict())

df = pd.DataFrame(data)
