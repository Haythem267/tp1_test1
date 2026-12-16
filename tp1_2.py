def lettre_vers_nombre(lettre):
    if len(lettre) != 1 or lettre not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        raise ValueError("Il faut une seule lettre majuscule.")
    else:
        return ord(lettre) - ord('A')


def Nombre_vers_lettre(n):
    return chr(ord('A') + n%26)

print("A--->",lettre_vers_nombre("A"))
print("B--->",lettre_vers_nombre("B"))
print("1--->",Nombre_vers_lettre(1))

print("hi")
