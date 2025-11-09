#!/usr/bin/env python3
""" Module proposant la classe ArbreHuffman """
from typing import TypeVar, Self
from functools import total_ordering

T = TypeVar('T')

class ArbreHuffmanErreur(Exception):
    """b"""

class DoitEtreUneFeuilleErreur(ArbreHuffmanErreur):
    """b"""

class NeDoitPasEtreUneFeuilleErreur(ArbreHuffmanErreur):
    """b"""

class ArbreHuffmanIncoherentErreur(ArbreHuffmanErreur):
    """b"""

@total_ordering
class ArbreHuffman[T]:
    """b"""
    def __init__(self, element=None, nb_occurrences=None, fils_gauche=None, fils_droit=None):
        """b"""
        if ((not element or not nb_occurrences) and \
                (not fils_gauche or not fils_droit)):
            raise ArbreHuffmanIncoherentErreur("Incohérence dans les paramètres")

        if (fils_gauche is not None and fils_droit is not None and \
        fils_gauche.equivalent(fils_droit)):
            raise ArbreHuffmanIncoherentErreur\
            (f"Les fils gauche {fils_gauche} et droit {fils_droit} ne peuvent pas être identiques")

        if isinstance(fils_droit, ArbreHuffman) and isinstance(fils_gauche, ArbreHuffman):
            nb_occurrences = fils_droit.nb_occurrences + fils_gauche.nb_occurrences
        self._nb_occurrences = nb_occurrences
        self._element = element
        self._fils_droit = fils_droit
        self._fils_gauche = fils_gauche

    @property
    def est_une_feuille(self) -> bool:
        """b"""
        return self._fils_droit is None and self._fils_gauche is None

    @property
    def nb_occurrences(self) -> int:
        """b"""
        if self._nb_occurrences is None:
            return 0
        return self._nb_occurrences

    @property
    def element(self) -> T:
        """b"""
        if not self.est_une_feuille:
            raise DoitEtreUneFeuilleErreur("L'arbre doit être une feuille")
        return self._element

    @property
    def fils_droit(self) -> Self:
        """b"""
        if self.est_une_feuille:
            raise NeDoitPasEtreUneFeuilleErreur("L'arbre ne doit pas être une feuille")
        return self._fils_droit

    @property
    def fils_gauche(self) -> Self:
        """b"""
        if self.est_une_feuille:
            raise NeDoitPasEtreUneFeuilleErreur("L'arbre ne doit pas être une feuille")
        return self._fils_gauche

    def equivalent(self, autre: Self) -> bool:
        """b"""
        if self.est_une_feuille and autre.est_une_feuille:
            return self.element == autre.element and self.nb_occurrences == autre.nb_occurrences
        try:
            return self.fils_droit.equivalent(autre.fils_droit) and \
            self.fils_gauche.equivalent(autre.fils_gauche)
        except NeDoitPasEtreUneFeuilleErreur:
            return False


    def __eq__(self, autre: Self) -> bool:
        return self.nb_occurrences == autre.nb_occurrences

    def __lt__(self, autre: Self) -> bool:
        return self.nb_occurrences < autre.nb_occurrences

    def __add__(self, autre: Self) -> Self:
        if isinstance(autre, ArbreHuffman):
            return ArbreHuffman(fils_gauche=self, fils_droit=autre)
        raise TypeError(f"Problème de type pour  +: '{type(self)}' et '{type(autre)}")

    def __str__(self):
        if self.est_une_feuille:
            return f"Feuille: {self.element}, Occurrences: {self.nb_occurrences}"
        return f"Noeud, Occurrences: {self.nb_occurrences}"

    def __repr__(self):
        if self.est_une_feuille:
            return f"Arbre de Huffman [Feuille: {self.element}, Occurrences: {self.nb_occurrences}]"
        return f"Arbre de Huffman [Noeud, Occurrences: {self.nb_occurrences}]"


def main():
    """b"""
    a = ArbreHuffman("yolloy", 1)
    b = ArbreHuffman("bebou", 3)
    c = a+b
    print(a)
    print(c)
    print(c.fils_droit)




if __name__ == "__main__":
    main()
