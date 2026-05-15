def get_text_by_class(soup, class_name):
    element = soup.find(class_=class_name)
    if element:
        text = element.get_text(strip=True)
        return clean_text(text)
    return "No disponible"