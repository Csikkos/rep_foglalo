class JegyFoglalas:

    def __init__(self, nev, jarat):

        self.nev = nev
        self.jarat = jarat

    def __str__(self):

        return (
            f"{self.nev} - "
            f"{self.jarat._jaratszam} - "
            f"{self.jarat._celallomas} - "
            f"{self.jarat._datum}"
        )