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