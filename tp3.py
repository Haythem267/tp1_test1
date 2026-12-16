def chiff(message,cle):
    result=""
    for lettre in message:
        if lettre.isascii() and lettre.isalpha():
            if lettre.isupper():
                base=ord('A')
            else:
                base=ord('a')
            position=ord(lettre) - base
            nouvelle_position=(position + cle) % 26
            result = result + chr(base + nouvelle_position)
        else : 
            result+=lettre
            return result 

        print(chiff("BOUNJOUR",3))
        print(chiff("CLE_!",B))