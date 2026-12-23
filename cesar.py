import string       # fournit les alphabets a-z et A-Z
import unicodedata  # permet de séparer une lettre de son accent

DECALAGE = 9  # nombre de lettres de décalage : a devient j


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
    mot = input("Entre un mot : ")
    print("Code César :", chiffrer(mot))
    #créer le 23/12/2026


if __name__ == "__main__":
    main()
