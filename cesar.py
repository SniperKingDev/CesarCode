"""Code César : chaque lettre est décalée de 9 rangs (a -> j, b -> k).

Les accents sont retirés avant le chiffrement.
Créé le 23/12/2026.
"""

import string       # fournit les alphabets a-z et A-Z
import unicodedata  # permet de séparer une lettre de son accent

DECALAGE = 9  # nombre de lettres de décalage


def retirer_accents(texte):
    """Transforme les lettres accentuées en lettres simples."""
    # NFD découpe "é" en deux caractères : "e" + l'accent
    decompose = unicodedata.normalize("NFD", texte)
    # On garde tout sauf les accents
    return "".join(c for c in decompose if not unicodedata.combining(c))


def chiffrer(texte, decalage=DECALAGE):
    """Renvoie le texte chiffré avec le code César."""
    resultat = ""

    for caractere in retirer_accents(texte):
        # On choisit l'alphabet pour conserver la casse
        if caractere in string.ascii_lowercase:
            alphabet = string.ascii_lowercase
        elif caractere in string.ascii_uppercase:
            alphabet = string.ascii_uppercase
        else:
            resultat += caractere  # espace, chiffre, ponctuation
            continue

        position = alphabet.index(caractere)  # a = 0, b = 1...
        # % 26 fait revenir au début après z
        resultat += alphabet[(position + decalage) % 26]

    return resultat


def main():
    """Chiffre des mots jusqu'à ce que l'utilisateur tape q."""
    while True:  # répète tant qu'on ne sort pas avec break
        mot = input("Entre un mot (q pour quitter) : ")

        if mot.lower() == "q":
            break  # sort de la boucle

        print("Code César :", chiffrer(mot))


# Lance main() seulement si on exécute ce fichier directement
if __name__ == "__main__":
    main()

# fait le 23/12/2026
#SniperKingDev all rights reserved