def chiff(message, cle):
    resultat = ""

    for lettre in message:
        if lettre.isascii() and lettre.isalpha():

            if lettre.isupper():
                base = ord("A")
            else:
                base = ord("a")

            position = ord(lettre) - base
            Nposition = (position + cle) % 26

            resultat = resultat + chr(base + Nposition)

        else:
            resultat += lettre

    return resultat


def dechiff(message,cle):
    return chiff(message,-cle)


print(chiff("HELLO", 3))
print(chiff("CLE_!", 3))

message = input("Entrez un message : ")
chiff1=chiff(message,3)
print("message claire:",message)
print("message chiffre:",chiff(message,3))
print("message dichifre:",dechiff(chiff1,3))

if message==dechiff(chiff1,3):
    print("vrai")

else:
    print("faux")