from abc import ABC, abstractmethod


class Jarat(ABC):

    def __init__(
        self,
        jaratszam,
        celallomas,
        jegyar,
        datum
    ):

        self._jaratszam = jaratszam
        self._celallomas = celallomas
        self._jegyar = jegyar
        self._datum = datum

    @abstractmethod
    def tipus(self):
        pass

    def __str__(self):

        return (
            f"{self._jaratszam} | "
            f"{self._celallomas} | "
            f"{self._datum} | "
            f"{self._jegyar} Ft"
        )