from podatki_preb import podatki_prebivalstvo
from podatki_starost import podatki_povprecna_starost

from grafi import (
    vse_starost_graf,
    top20_starost_graf,
    top10_prebivalstvo_graf
)


def najvec_prebivalcev(preb):
    drzava, stevilo = max(preb.items(), key=lambda x: x[1])
    print(f"Največ prebivalcev ima {drzava}: {stevilo}")


def najmanj_prebivalcev(preb):
    drzava, stevilo = min(preb.items(), key=lambda x: x[1])
    print(f"Najmanj prebivalcev ima {drzava}: {stevilo}")


def povprecna_starost_svet(starost):
    povprecje = sum(starost.values()) / len(starost)
    print(f"Povprečna starost glede na vse vnešene države je {povprecje:.2f} let.")


def najnizja_starost(starost):
    drzava, vrednost = min(starost.items(), key=lambda x: x[1])
    print(f"Najnižja povprečna starost je v državi {drzava}: {vrednost} let.")


def najvisja_starost(starost):
    drzava, vrednost = max(starost.items(), key=lambda x: x[1])
    print(f"Najvišja povprečna starost je v državi {drzava}: {vrednost} let.")



def meni_grafov(preb, starost):
    while True:
        print("\n--- MENI GRAFOV ---")
        print("1. Graf povprečne starosti za vse države")
        print("2. Graf top 20 držav po povprečni starosti")
        print("3. Graf top 10 držav po številu prebivalcev")
        print("0. Nazaj")

        izbira = input("Izberi številko grafa: ")

        if izbira == "1":
            vse_starost_graf(starost)
        elif izbira == "2":
            top20_starost_graf(starost)
        elif izbira == "3":
            top10_prebivalstvo_graf(preb)
        elif izbira == "0":
            break
        else:
            print("Napačna izbira.")


def glavni_meni():
    print("Nalaganje podatkov ...")

    preb = podatki_prebivalstvo()
    starost = podatki_povprecna_starost()

    while True:
        print("\n--- GLAVNI MENI ---")
        print("1. Katera država ima največ prebivalcev")
        print("2. Katera država ima najmanj prebivalcev")
        print("3. Povprečna starost na svetu")
        print("4. Država z najnižjo povprečno starostjo")
        print("5. Država z najvišjo povprečno starostjo")
        print("6. Prikaz grafov")
        print("0. Izhod")

        izbira = input("Izberi možnost: ")

        if izbira == "1":
            najvec_prebivalcev(preb)
        elif izbira == "2":
            najmanj_prebivalcev(preb)
        elif izbira == "3":
            povprecna_starost_svet(starost)
        elif izbira == "4":
            najnizja_starost(starost)
        elif izbira == "5":
            najvisja_starost(starost)
        elif izbira == "6":
            meni_grafov(preb, starost)
        elif izbira == "0":
            print("Program se je končal.")
            break
        else:
            print("Napačna izbira. Poskusi znova.")


glavni_meni()