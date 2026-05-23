from modellek.legitarsasag import LegiTarsasag
from uti.adatbetoltes import adatok_betoltese


def menu():

    print("\n--- Repülőjegy Foglalási Rendszer ---")
    print("1 - Foglalás")
    print("2 - Lemondás")
    print("3 - Foglalások")
    print("4 - Járatok")
    print("0 - Kilépés")


legitarsasag = LegiTarsasag(
    "PythonAir"
)

adatok_betoltese(
    legitarsasag
)

while True:

    menu()

    valasztas = input(
        "Menüpont: "
    )

    if valasztas == "1":

        print("\n--- Jegy foglalás ---")

        nev = input("Név: ")

        legitarsasag.listaz_jaratok()

        jaratszam = input(
            "\nJáratszám: "
        )

        datum = input(
            "Dátum: "
        )

        legitarsasag.jegy_foglalas(
            nev,
            jaratszam,
            datum
        )

    elif valasztas == "2":

        print("\n--- Foglalás lemondása ---")

        nev = input("Név: ")

        jaratszam = input(
            "Járatszám: "
        )

        datum = input(
            "Dátum: "
        )

        legitarsasag.foglalas_lemondas(
            nev,
            jaratszam,
            datum
        )

    elif valasztas == "3":

        legitarsasag.foglalasok_listazasa()

    elif valasztas == "4":

        legitarsasag.listaz_jaratok()

    elif valasztas == "0":

        print("\nKilépés...")
        break

    else:

        print("\nHibás menüpont!")