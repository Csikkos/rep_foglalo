from modellek.jegy_foglalas import JegyFoglalas


class LegiTarsasag:

    def __init__(self, nev):

        self.nev = nev
        self.jaratok = []
        self.foglalasok = []

    def jarat_hozzaadas(self, jarat):

        self.jaratok.append(jarat)

    def foglalas_hozzaadas(self, foglalas):

        self.foglalasok.append(foglalas)

    def listaz_jaratok(self):

        print("\n--- Elérhető járatok ---\n")

        for jarat in self.jaratok:

            print(
                f"Járatszám: {jarat._jaratszam} | "
                f"Célállomás: {jarat._celallomas} | "
                f"Dátum: {jarat._datum} | "
                f"Ár: {jarat._jegyar} Ft | "
                f"Típus: {jarat.tipus()}"
            )

    def jegy_foglalas(
        self,
        nev,
        jaratszam,
        datum
    ):

        kivalasztott = None

        for jarat in self.jaratok:

            if (
                jarat._jaratszam == jaratszam
                and jarat._datum == datum
            ):

                kivalasztott = jarat
                break

        if kivalasztott is None:

            print("\nNincs ilyen járat!")
            return

        for foglalas in self.foglalasok:

            if (
                foglalas.nev == nev
                and foglalas.jarat._jaratszam == jaratszam
                and foglalas.jarat._datum == datum
            ):

                print(
                    "\nErre a járatra már van foglalás!"
                )

                return

        uj_foglalas = JegyFoglalas(
            nev,
            kivalasztott
        )

        self.foglalasok.append(
            uj_foglalas
        )

        print(
            f"\nFoglalás sikeres!"
            f"\nFizetendő: "
            f"{kivalasztott._jegyar} Ft"
        )

    def foglalas_lemondas(
        self,
        nev,
        jaratszam,
        datum
    ):

        for foglalas in self.foglalasok:

            if (
                foglalas.nev == nev
                and foglalas.jarat._jaratszam == jaratszam
                and foglalas.jarat._datum == datum
            ):

                self.foglalasok.remove(
                    foglalas
                )

                print(
                    "\nFoglalás törölve!"
                )

                return

        print(
            "\nNincs ilyen foglalás!"
        )

    def foglalasok_listazasa(self):

        print("\n--- Foglalások ---\n")

        if len(self.foglalasok) == 0:

            print("Nincs foglalás.")
            return

        for foglalas in self.foglalasok:

            print(foglalas)