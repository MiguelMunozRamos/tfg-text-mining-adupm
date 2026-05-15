import requests
from bs4 import BeautifulSoup

base_url = "https://oa.upm.es/cgi/search/simple?q=TFG&_action_search=Buscar&_action_search=Search&_order=bytitle&basic_srchtype=ALL&_satisfyall=ALL"

headers = {
    "User-Agent": "Mozilla/5.0"
}

tfg_links = []
offset = 0
max_tfgs = 500  

while len(tfg_links) < max_tfgs:
    url = f"{base_url}&search_offset={offset}"
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    for link in soup.find_all("a", href=True):
        href = link["href"]
        if href.startswith("/"):
            href = "https://oa.upm.es" + href
        if href.startswith("https://oa.upm.es/") and href[19:23].isdigit() and href.endswith("/"):
            tfg_links.append(href)

    tfg_links = list(set(tfg_links))
    if len(tfg_links) >= max_tfgs:
        break

    offset += 25

with open("enlaces.txt", "w") as file:
    for link in tfg_links:
        file.write(link + "\n")

print(f"Se encontraron {len(tfg_links)} TFGs y se han guardado en 'enlaces.txt'.")
