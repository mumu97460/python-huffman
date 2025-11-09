#!/usr/bin/env python3
""" Module compresseur """
from typing import Dict
import io
import logging
from huffman.compteur import Compteur
from huffman.arbre_huffman import ArbreHuffman
from huffman.file_de_priorite import FileDePriorite
from huffman.code_binaire import CodeBinaire, Bit
from typing import Union

LOGGER = logging.getLogger()

NB_OCTETS_CODAGE_INT = 4

# @u:start precedentTP

def statistiques(source: io.BufferedReader) -> (Compteur, int):
    """ fonction qui retourne le nombre d'occurences (Compteur)
d'un flux d'octets et ainsi que le nombre d'octets"""

    #with open(path,'rb') as f:
    compteur = Compteur()
    longueur = 0
    source.seek(0)
    for octets in source:
        for octet in octets:
            compteur.incrementer(octet)
            longueur += 1
    return (compteur, longueur)




def arbre_de_huffman(stat: Compteur) -> ArbreHuffman:
    """ fonction qui retourne un arbre d'huffman à partir d'un compteur """

    file = FileDePriorite()
    for elt in range(256):
        if stat.nb_occurrences(elt) != 0:
            feuille = ArbreHuffman(elt,stat.nb_occurrences(elt))
            file.enfiler(feuille)

    while len(file) != 1:
        fiston_gauche = file.defiler()
        fiston_droit = file.defiler()
        file.enfiler(fiston_gauche + fiston_droit)

    return file.defiler()




def codes_binaire(abr: ArbreHuffman) -> Dict[int, CodeBinaire]:
    """ fonction qui retourne le code binaire de tous les éléments
d'un arbre d'Huffman """

    dico = {}
    def parcourir(arbre : ArbreHuffman, cb : CodeBinaire):
        if arbre.est_une_feuille:
            dico[arbre.element] = cb
        else:
            parcourir(arbre.fils_gauche, cb + CodeBinaire(Bit.BIT_0))
            parcourir(arbre.fils_droit, cb + CodeBinaire(Bit.BIT_1))
    parcourir(abr, CodeBinaire())
    return dico




def compresser(destination: io.RawIOBase,
               source: io.RawIOBase,
               nb_octets_pour_serialisation_des_int: int=4,
               ordre_pour_serialisation_des_int='big') -> None:
    """ fonction qui compresse les données de source dans destination """

    stats, longueur = statistiques(source)        
    destination.seek(0)
    source.seek(0)
    destination.write(bytes([52, 50]))
    cpt = 0
    for i in range(256):
        if stats.nb_occurrences(i) > 0:
            cpt += 1

    def rep_binaire(liste : list(Bit)) -> int:
        octet = 0
        for i in range(len(liste)):
            octet |= liste[7-i].value*2**i
        print(f"fin :{octet:>08b}")
        print(octet)
        return octet

    if longueur == 0:
        destination.write(bytes([longueur]))

    elif longueur == 1 or cpt == 1:
        destination.write(b"\x01")
        destination.write(longueur.to_bytes(
            nb_octets_pour_serialisation_des_int,
            ordre_pour_serialisation_des_int
        ))
        liste_stats = [stats.nb_occurrences(elt) for elt in range(256)]
        for i in liste_stats:
            destination.write(int.to_bytes(i, nb_octets_pour_serialisation_des_int,\
            ordre_pour_serialisation_des_int))
        destination.write(ord(source.read(1)).to_bytes(1, byteorder='big'))

    else:
        destination.write(bytes([2]))
        destination.write(int(longueur).to_bytes(nb_octets_pour_serialisation_des_int,\
        ordre_pour_serialisation_des_int))
        liste_stats = [stats.nb_occurrences(elt) for elt in range(256)]
        for i in liste_stats:
            destination.write(int.to_bytes(i, nb_octets_pour_serialisation_des_int,\
            ordre_pour_serialisation_des_int))

        tampon = [Bit.BIT_0]*8
        compteur = 0
        rang_bits = 0

        table_codage = codes_binaire(arbre_de_huffman(stats))

        for octets in source:
            for octet in octets:
                for i in range(len(table_codage[octet])):
                    if rang_bits == 7 and compteur < longueur:
                        tampon[7-rang_bits] = table_codage[octet][i]
                        destination.write(bytes([rep_binaire(tampon)]))
                        rang_bits = 0
                    elif rang_bits != 7 and compteur < longueur:
                        tampon[7-rang_bits] = table_codage[octet][i]
                        rang_bits += 1
                    else:
                        tampon[0:7-rang_bits] = [Bit.BIT_0 for i in range(8-rang_bits)]
                        destination.write(bytes([rep_binaire(tampon)]))
                compteur += 1
                #c = c() : on utilise le call de la meta class
                #c() : on utilise le call de la classe (fct)




# @u:end precedentTP

def decompresser(destination: io.RawIOBase,
                 source: io.RawIOBase,
                 nb_octets_pour_serialisation_des_int: int=4,
                 ordre_pour_serialisation_des_int='big') -> None:
    """ fichier qui décompresse les données destination dans source """
# @u:start decompresser

    destination.seek(0)
    source.seek(0) 
    stats = Compteur()

    def parcourir_rec(abr: ArbreHuffman, contenu, index, rang_bits, l, cpt):
        if rang_bits == -1:
                rang_bits = 7
                index += 8
        if abr.est_une_feuille:
            destination.write(bytes([abr.element]))
            cpt += 1
            return (index, rang_bits, cpt)  
        else:
            if rang_bits == -1:
                rang_bits = 7
                index += 8
            print(contenu[rang_bits + index])
            if contenu[rang_bits + index] == 0:
                return parcourir_rec(abr.fils_gauche, contenu, index, rang_bits-1, l, cpt)
            else:
                return parcourir_rec(abr.fils_droit, contenu, index, rang_bits-1, l, cpt)

    def parcourir(abr: ArbreHuffman, contenu, index, rang_bits, l, cpt):
        if index < len(contenu) or cpt < l:
            index , rang_bits, cpt = parcourir_rec(abr, contenu, index, rang_bits, l, cpt)
            parcourir(abr, contenu, index, rang_bits, l, cpt)

    contenu_stats = []
    id_huff = []
    cpt = 0
    verification = False
    longueur = -1
    config = False
    contenu_ultime = []
    for octets in source:
        for octet in octets:
            if cpt < 2:
                id_huff.append(octet)
                cpt += 1
            else:
                if id_huff == [52, 50]:
                    verification = True
            if verification :
                if cpt < 3 + 257 * nb_octets_pour_serialisation_des_int:
                    contenu_stats.append(octet)
                    cpt += 1
                else:
                    if contenu_stats[0] != 0:
                        if longueur == -1 :                        
                            longueur = int.from_bytes(contenu_stats[1 : nb_octets_pour_serialisation_des_int + 1 ], byteorder=ordre_pour_serialisation_des_int)

                        for i in range(1, 257):
                            stats.fixer(i-1, int.from_bytes(contenu_stats[nb_octets_pour_serialisation_des_int * i + 1: nb_octets_pour_serialisation_des_int * (i+1) + 1], byteorder=ordre_pour_serialisation_des_int))
                        
                        if contenu_stats[0] == 1:
                            for i in range(longueur):
                                destination.write(bytes([stats.elements_plus_frequents[0]]))
                            #print(f"Éléments plus fréquents écrits {longueur} fois")
                        
                        if contenu_stats[0] == 2:
                            if not config:
                                arbre = arbre_de_huffman(stats)
                                table_codage = codes_binaire(arbre)
                                config = True
                            octet_a_bit = format(octet, '08b')
                            for bit in octet_a_bit:
                                contenu_ultime.append(int(bit))
        parcourir(arbre, contenu_ultime, 0, 7, longueur, 0)


                            
                    
# @u:end decompresser


if __name__ == "__main__":
    pass
