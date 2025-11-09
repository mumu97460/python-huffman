#!/usr/bin/python3
# -*- coding: utf-8 -*-

from huffman.compresseur import compresser
from huffman.compresseur import decompresser
import argparse
import os
import logging

logger = logging.getLogger()

#!/usr/bin/python3
# -*- coding: utf-8 -*-

from huffman.compresseur import compresser
from huffman.compresseur import decompresser
import argparse
import os
import logging

logger = logging.getLogger()

def compresser_fichier(nom_fichier_source, nom_fichier_destination):
    # @u:start compresser_fichier
    try:
        with open(nom_fichier_source, 'rb') as source, open(nom_fichier_destination, 'wb') as destination:
            compresser(destination, source)
        logger.info(f"Compression de {nom_fichier_source} vers {nom_fichier_destination} réussie.")
    except Exception as e:
        logger.error(f"Erreur lors de la compression de {nom_fichier_source}: {e}")
    # @u:end compresser_fichier

def decompresser_fichier(nom_fichier_source, nom_fichier_destination):
    # @u:start decompresser_fichier
    try:
        with open(nom_fichier_source, 'rb') as source, open(nom_fichier_destination, 'wb') as destination:
            decompresser(destination, source)
        logger.info(f"Décompression de {nom_fichier_source} vers {nom_fichier_destination} réussie.")
    except Exception as e:
        logger.error(f"Erreur lors de la décompression de {nom_fichier_source}: {e}")
    # @u:end decompresser_fichier

def main():
    # @u:start main
    parser = argparse.ArgumentParser(description="Compresser/Décompresser avec Huffman", prog="huffman")
    parser.add_argument('-c', '--compresser', help="Compresser un fichier", metavar="fichier_source fichier_destination", nargs=2)
    parser.add_argument('-d', '--decompresser', help="Décompresser un fichier", metavar="fichier_source fichier_destination", nargs=2)
    parser.add_argument('-v', '--verbose', action='store_true', help="Afficher des informations détaillées")

    args = parser.parse_args()

    if args.verbose:
        logging.basicConfig(level=logging.INFO)

    if args.compresser:
        compresser_fichier(args.compresser[0], args.compresser[1])
    elif args.decompresser:
        decompresser_fichier(args.decompresser[0], args.decompresser[1])
    else:
        parser.print_help()
    # @u:end main

if __name__ == "__main__":
    main()

        
if __name__ == "__main__":
    main()
