import matplotlib.pyplot as plt

def vse_starost_graf(starost):
    urejeno = sorted(starost.items(), key=lambda x: x[1])

    drzave = [x[0] for x in urejeno]
    vrednosti = [x[1] for x in urejeno]

    barve_osnovne = ["red", "blue", "green", "orange"]
    barve = [barve_osnovne[i % 4] for i in range(len(drzave))]

    plt.figure(figsize=(20, 8))
    plt.bar(drzave, vrednosti, color=barve)
    plt.xticks(rotation=90, fontsize=6)
    plt.xlabel("Država")
    plt.ylabel("Povprečna starost")
    plt.title("Mediana starosti po državah (2024)")
    plt.tight_layout()
    plt.show()


def top20_starost_graf(starost):
    urejeno = sorted(starost.items(), key=lambda x: x[1], reverse=True)[:20]

    drzave = [x[0] for x in urejeno]
    vrednosti = [x[1] for x in urejeno]

    barve = plt.cm.tab20(range(len(drzave)))

    plt.figure(figsize=(12, 6))
    plt.bar(drzave, vrednosti, color=barve)
    plt.xticks(rotation=90)
    plt.xlabel("Država")
    plt.ylabel("Povprečna starost")
    plt.title("Top 20 držav po mediani starosti (2024)")
    plt.tight_layout()
    plt.show()



def top10_prebivalstvo_graf(preb):
    top10 = sorted(preb.items(), key=lambda x: x[1], reverse=True)[:10]

    drzave = [x[0] for x in top10]
    prebivalci = [x[1] for x in top10]

    plt.figure(figsize=(10, 8))
    plt.pie(
        prebivalci,
        labels=drzave,
        autopct="%1.1f%%",
        startangle=140,
        shadow=True,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 11}
    )

    plt.title(
        "Top 10 držav po številu prebivalcev",
        fontsize=18,
        fontweight="bold"
    )

    plt.tight_layout()
    plt.show()

