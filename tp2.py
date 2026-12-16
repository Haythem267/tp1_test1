def caezar(texte, decalage):
    resultat = ""
    for lettre in texte:
        if lettre.isAscii() and lettre.isalpha() :
            if lettre.isupper():
                base=ord('A')
            else:
                base=ord('a')
            position=ord(lettre) - base
            nouvelle_position=(position + decalage) % 26
            resultat = resultat + chr(base + nouvelle_position)
        else:
            resultat = resultat + lettre
    return resultat

caezar("Bonjour", 3)