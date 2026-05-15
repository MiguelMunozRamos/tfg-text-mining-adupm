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