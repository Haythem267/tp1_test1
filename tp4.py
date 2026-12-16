from math import gcd 

def ele_inversible(n):
    liste1=[]
    for k in range(n):
        if gcd(k, n) == 1:
                liste1.append(k)

    return liste1
L1=[5,4,19,8]
for i in L1:
    print("Les éléments inversibles de", i, "sont:", ele_inversible(i))


def operationA(a, b):
    return a + b

def operationM(a, b):
    return a * b

def addition_mod_4(a, b):
    return (a + b) % 4
def very_stab(ele,operation):
    for a in ele:
        for b in ele:
            if operation(a, b) not in ele:
                return False
    return True
E4 = {0, 1, 2, 3}
print("stable for addition_mod_4:", very_stab(E4, addition_mod_4))
def sosiativity(operation, ele):
    for a in ele:
        for b in ele:
            for c in ele:
                if operation(operation(a, b), c) != operation(a, operation(b, c)):
                    return False
    return True
print("associative:", sosiativity(addition_mod_4, E4))


def verif_neutre(operation, ele):
    for e in ele:
        ok = True
        for a in ele:
            if operation(e, a) != a or operation(a, e) != a:
                ok = False
                break
        if ok:
            return e
    return None
print(" element neutre:", verif_neutre(addition_mod_4, E4))

def inverse_element(operation, ele, neutre):
    if neutre is None:
        return None
    for a in ele:
        exist=False
        for b in ele:
            if operation(a, b) == neutre and operation(b, a) == neutre:
                exist=True
                break
        if not exist:
            return False
    return True

print("inverse element:", inverse_element(addition_mod_4, E4, verif_neutre(addition_mod_4, E4)))


///////////////////////
def verif_groupe(operation, ele):
    if very_stab(ele, operation) and sosiativity(operation, ele) and verif_neutre(operation, ele) is not None and inverse_element(operation, ele, verif_neutre(operation, ele)):
        return True
    return False

print("groupe:", verif_groupe(addition_mod_4, E4))