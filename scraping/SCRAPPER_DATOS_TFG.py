import requests
from bs4 import BeautifulSoup
import re
import time
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# Función para extraer texto limpio de una clase específica
def get_text_by_class(soup, class_name):
    element = soup.find(class_=class_name)
    if element:
        text = element.get_text(strip=True)
        return clean_text(text)
    return "No disponible"

# Función para limpiar texto
def clean_text(text):
    text = re.sub(r'^(Título|Autor/es|Director/es|Palabras Clave Informales|Escuela|Departamento|Resumen):', '', text, flags=re.IGNORECASE)
    return text.strip()

# Función para extraer solo nombres de directores correctamente
def extract_directors(soup, class_name):
    directors_section = soup.find(class_=class_name)
    if not directors_section:
        return "No disponible"
    
    # Buscar todos los elementos <li> dentro de la lista de directores
    directors = []
    for li in directors_section.find_all("li"):
        name_span = li.find("span", class_="person_name")
        if name_span:
            directors.append(name_span.get_text(strip=True))

    return "; ".join(directors) if directors else "No disponible"

# Leer los enlaces desde el archivo
with open("enlaces.txt", "r", encoding="utf-8") as f:
    enlaces = [line.strip() for line in f.readlines()]

# Archivo donde se guardará la información
output_file = "Datos_raw.txt"

with open(output_file, "w", encoding="utf-8") as f_out:
    for enlace in enlaces:
        try:
            # Hacer petición HTTP
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(enlace,
                           headers=headers,
                           verify=False,      
                           timeout=10)             
            soup = BeautifulSoup(response.text, "html.parser")

            # Extraer información
            titulo = get_text_by_class(soup, "title")
            autores = get_text_by_class(soup, "creators")
            directores = extract_directors(soup, "contributors")
            palabras_clave = get_text_by_class(soup, "keywords")
            escuela = get_text_by_class(soup, "institution")
            departamento = get_text_by_class(soup, "department")
            resumen = get_text_by_class(soup, "ep_field_para")

            # Guardar en el archivo
            f_out.write(f"Enlace: {enlace}\n")
            f_out.write(f"Título: {titulo}\n")
            f_out.write(f"Autores: {autores}\n")
            f_out.write(f"Director/es: {directores}\n")
            f_out.write(f"Palabras Clave: {palabras_clave}\n")
            f_out.write(f"Escuela: {escuela}\n")
            f_out.write(f"Departamento: {departamento}\n")
            f_out.write(f"Resumen: {resumen}\n")
            f_out.write("="*80 + "\n")

            print(f"Procesado: {enlace}")
            time.sleep(1)  # Para evitar bloqueos

        except Exception as e:
            print(f"Error con {enlace}: {e}")

print(f"\nInformación guardada en {output_file}")
