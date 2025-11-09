#!/usr/bin/env python3
"""pass"""
from enum import Enum
from typing import Union, Self

class AuMoinsUnBitErreur(Exception):
    """pass"""


class Bit(Enum):
    """pass"""
    BIT_0 = 0
    BIT_1 = 1

class CodeBinaire:
    """pas bien """
    def __init__(self, bit : Union[Bit, None] = None, *bits : Bit):
        """pass"""
        if not isinstance(bit, Union[Bit, None]):
            raise TypeError("impossible de creer le code binaire avec autre chose qu'un bit")
        if not all(isinstance(b, Bit) for b in bits):
            raise TypeError("impossible de creer le code binaire avec autre chose qu'un bit !")
        if bit is None:
            self._les_bits = []
        else:
            self._les_bits = [bit] + list(bits)


    def ajouter(self, bit : Bit) -> None:
        """pass"""
        if not isinstance(bit, Bit):
            raise TypeError("impossible d'ajouter au code binaire autre chose qu'un bit")
        if self.est_vide:
            self._les_bits = [bit]
        else:
            self._les_bits.append(bit)

    def __len__(self):
        return len(self._les_bits)

    @property
    def est_vide(self):
        """pass"""
        return not self._les_bits

    def __getitem__(self, ind : Union[int,slice]) -> Union[Bit, Self]:
        if isinstance(ind, int):
            return self._les_bits[ind]
        if isinstance(ind, slice):
            return CodeBinaire(*self._les_bits[ind])
        raise TypeError("ce n'est pas un entier ni une sequence pour codebinaire")


    def __setitem__(self, ind :  Union[int,slice], val) -> None:
        if isinstance(ind, int):
            self._les_bits[ind] = val
        elif isinstance(ind, slice):
            self._les_bits[ind] = val
        else:
            raise TypeError("ce n'est pas un entier ni une sequence pour codebinaire")

    def __delitem__(self, ind :  Union[int,slice]) -> None:
        if len(self) < 2:
            raise AuMoinsUnBitErreur("le code binaire est vide")
        del self._les_bits[ind]

    def __iter__(self):
        return iter(self._les_bits)

    def __repr__(self):
        """"""
        it = ""
        for i in range(len(self)):
            it += str(self._les_bits[i])
            if i < len(self)-1:
                it += ", "
        return f"CodeBinaire({it})"

    def __eq__(self, autre : Self):
        return self._les_bits == autre._les_bits

    def __hash__(self):
        return 7*hash(self._les_bits)

    #def __str__(self):
    #    return f"{[1 if bit is Bit.BIT_1 else 0 for bit in self._les_bits]}"

    def __str__(self):
        it = ""
        for bit in self._les_bits:
            it += "1" if bit is Bit.BIT_1 else "0"
        return it

    def __add__(self, autre : Self):
        if not isinstance(autre, CodeBinaire):
            raise TypeError("On ne peut qu'ajouter des codes binaires")
        return CodeBinaire(*self._les_bits, *autre._les_bits)


def main():
    """pass"""
    c = CodeBinaire(Bit.BIT_0, Bit.BIT_1)
    c1 = CodeBinaire(Bit.BIT_0)
    cb = CodeBinaire()
    print(cb)
    print(repr(cb))
    print(c1 + c)


    cb.ajouter(Bit.BIT_0)
    print(cb)
    print(repr(c))
    print(c)
    c.ajouter(Bit.BIT_0)
    bit = Bit.BIT_0
    print(bit)
    print(len(c))
    print(c[1:3])
    try:
        del c[0]
    except AuMoinsUnBitErreur as e:
        print(f"erreur dans le defilement : {e}")
    print("yolloy")
    print(c)
    for b in c:
        print(b)
    c = CodeBinaire(Bit.BIT_1, Bit.BIT_0, Bit.BIT_0)
    print(repr(c) == "CodeBinaire(Bit.BIT_1, Bit.BIT_0, Bit.BIT_0)")

if __name__ == "__main__":
    main()
