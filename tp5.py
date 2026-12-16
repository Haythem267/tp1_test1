def est_premier(n):
    if n < 2:
        return False
    for i in range(2, n-1):
        if n % i == 0:
            return False
    return True

print(est_premier(56))



def pgcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def inversible(n):
    liste1 = []
    for i in range(1,n):
        if pgcd(n, i) == 1:
            liste1.append(i)
    return liste1

print(inversible(13))


/////////////////////////
def gg(n):
    if sum(inversible(n)) == n - 1:
        return True
    else:
        return False

print(gg(13))