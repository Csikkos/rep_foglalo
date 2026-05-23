from modellek.belfoldi_jarat import BelfoldiJarat
from modellek.nemzetkozi_jarat import NemzetkoziJarat
from modellek.jegy_foglalas import JegyFoglalas


def adatok_betoltese(legitarsasag):

    jaratok = [

        BelfoldiJarat(
            "B101",
            "Budapest",
            15000,
            "2026-06-01"
        ),

        BelfoldiJarat(
            "B101",
            "Budapest",
            17000,
            "2026-06-03"
        ),

        BelfoldiJarat(
            "B202",
            "Debrecen",
            12000,
            "2026-06-02"
        ),

        BelfoldiJarat(
            "B202",
            "Debrecen",
            13000,
            "2026-06-06"
        ),

        NemzetkoziJarat(
            "N303",
            "London",
            85000,
            "2026-06-05"
        ),

        NemzetkoziJarat(
            "N303",
            "London",
            91000,
            "2026-06-12"
        )
    ]

    for jarat in jaratok:

        legitarsasag.jarat_hozzaadas(
            jarat
        )

    foglalasok = [

        JegyFoglalas(
            "Kiss Péter",
            jaratok[0]
        ),

        JegyFoglalas(
            "Nagy Anna",
            jaratok[2]
        ),

        JegyFoglalas(
            "Szabó Márk",
            jaratok[4]
        ),

        JegyFoglalas(
            "Tóth Lili",
            jaratok[1]
        ),

        JegyFoglalas(
            "Kovács Dávid",
            jaratok[3]
        ),

        JegyFoglalas(
            "Molnár Eszter",
            jaratok[5]
        )
    ]

    for foglalas in foglalasok:

        legitarsasag.foglalas_hozzaadas(
            foglalas
        )