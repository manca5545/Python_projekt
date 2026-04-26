import requests
import re
import html
import time

def pretvori(num):
    return float(num.replace(",", ".").strip())

def ocisti(besedilo):
    besedilo = re.sub(r"<style.*?</style>", "", besedilo, flags=re.DOTALL)
    besedilo = re.sub(r"<script.*?</script>", "", besedilo, flags=re.DOTALL)
    besedilo = re.sub(r"<.*?>", "", besedilo)
    besedilo = html.unescape(besedilo)
    besedilo = besedilo.replace("\xa0", " ")
    besedilo = re.sub(r"\[.*?\]", "", besedilo)
    besedilo = re.sub(r"\s+", " ", besedilo)
    return besedilo.strip()

def podatki_povprecna_starost():
    """Slovar država: 2024 combined median age"""

    url = "https://en.wikipedia.org/wiki/List_of_countries_by_median_age"

    headers = {
        "User-Agent": "MancaPythonProject/1.0 (school project; contact: example@example.com)"
    }

    time.sleep(1)

    r = requests.get(url, headers=headers, timeout=10)

    if r.status_code != 200:
        print("Napaka pri prenosu strani:", r.status_code)
        print("Wikipedia te je mogoče začasno blokirala zaradi preveč zahtevkov.")
        return {}

    stran = r.text

    tabela_match = re.search(
        r'<table[^>]*class="[^"]*wikitable[^"]*"[^>]*>(.*?)</table>',
        stran,
        re.DOTALL
    )

    if not tabela_match:
        print("Tabele nisem našel.")
        return {}

    tabela = tabela_match.group(1)
    vrstice = re.findall(r"<tr.*?>(.*?)</tr>", tabela, re.DOTALL)

    starost = {}

    for vrstica in vrstice:
        celice = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", vrstica, re.DOTALL)
        podatki = [ocisti(c) for c in celice]

        if len(podatki) >= 3:
            drzava = podatki[0]
            vrednost = podatki[2]  # 2024 combined

            stevilo = re.search(r"\d+(?:[.,]\d+)?", vrednost)

            if drzava and stevilo:
                try:
                    starost[drzava] = pretvori(stevilo.group(0))
                except ValueError:
                    pass

    return starost

starost = podatki_povprecna_starost()

