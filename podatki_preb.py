import requests
import re
import html

def ocisti(s):
    s = re.sub(r"<sup.*?</sup>", "", s, flags=re.DOTALL)
    s = re.sub(r"<.*?>", "", s)
    return html.unescape(s).strip()

def pretvori(num):
    return int(re.sub(r"[^\d]", "", num))

def podatki_prebivalstvo():
    url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"
    headers = {"User-Agent": "Mozilla/5.0"}

    html_koda = requests.get(url, headers=headers).text

    vrstice = re.findall(r"<tr[^>]*>(.*?)</tr>", html_koda, re.DOTALL)

    prebivalstvo = {}

    for vrstica in vrstice:
        celice = re.findall(r"<td[^>]*>(.*?)</td>", vrstica, re.DOTALL)

        if len(celice) >= 2:
            drzava = ocisti(celice[0])   
            preb = ocisti(celice[1])     

            if drzava.lower() == "world":
                continue

            m = re.search(r"\d[\d,]*", preb)
            if m:
                prebivalstvo[drzava] = pretvori(m.group())

    return prebivalstvo


preb = podatki_prebivalstvo()



