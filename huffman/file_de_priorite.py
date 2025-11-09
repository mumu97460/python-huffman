#!/usr/bin/env python3
""" Module proposant la classe FileDePriorite """

from typing import Any, Callable
#from typing import Self

class FileDePrioriteVideErreur(Exception):
    """Exception FileDePrioriteVideErreur"""


class ElementNonComparableErreur(Exception):
    """Exception ElementNonComparableErreur"""


class FileDePriorite():
    """ blabla """
    def __init__(self, elements : tuple = (), cle : Callable = lambda e : e):
        self._la_cle = cle
        self._les_elements = []
        for e in elements:
            self.enfiler(e)

    @property
    def est_vide(self) -> bool:
        """ blabla """
        return not self._les_elements

    def enfiler(self, element: Any) -> None:
        """ blabla """
        i: int = 0
        if not self.est_vide and element not in self._les_elements:
            try:
                self._les_elements[0] < element
            except TypeError as e:
                #pylint version 3.12
                raise ElementNonComparableErreur("Elements non comparables") from e
        while i < len(self._les_elements) and self._la_cle(element) < \
        self._la_cle(self._les_elements[i]):
            i += 1
        self._les_elements.insert(i, element)


    def defiler(self) -> Any:
        """ blabla """
        if self.est_vide:
            raise FileDePrioriteVideErreur("la file est vide")
        return self._les_elements.pop()

    @property
    #def element(self) -> Any:
    #    if self.est_vide:
    #        raise FileDePrioriteVideErreur(f"la file est vide")
    #    return self._les_elements[0]
    def element(self) -> Any:
        """ blabla """
        if self.est_vide:
            raise FileDePrioriteVideErreur("la file est vide")
        return self._les_elements[-1]  # Accès au premier élément au lieu du dernier


    def __iter__(self):
        return iter(self._les_elements)

    def __repr__(self):
        return f"FileDePriorite({self._les_elements})"

    def __eq__(self, autre : "FileDePriorite"):
        return self._les_elements == autre._les_elements
    def __len__(self):
        return len(self._les_elements)



def main():
    """b"""
    f = FileDePriorite((1,6,4,3))
    f1 = FileDePriorite()
    print(f"File de priorité : {f}")
    try:
        f1.defiler()
    except FileDePrioriteVideErreur as e:
        print(f"Erreur dans le défilement : {e}")
    #t = (1,6,4,3)
    #print(f"tuple {t}")
    print(f"File de priorité : {f}")
    print(f"{f.element}")
    f.enfiler(5)
    print(f"Ajout de 5 : {f}")
    print(f"defilement : {f.defiler()}")
    try:
        f.enfiler(complex(1, 2))
    except ElementNonComparableErreur as e:
        print(f"Erreur lors de l'enfilement : {e}")

    f.enfiler(1)
    f.enfiler(1.0)
    print(f)

    try:
        f.enfiler("aa")
    except ElementNonComparableErreur as e:
        print(f"Erreur lors de l'enfilement : {e}")

    print(f)

if __name__ == "__main__":
    main()
