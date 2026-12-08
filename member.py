from cs115 import *

def member(x, L):
    if L==[]:
        return False
    elif L[0]== x:
        return True
    else:
        return member(x,L[1:])

def map(f, L):
    if L==[]:
        return []
    # (an extra f(L[0]) call here applied f twice to every element)
    return [f(L[0])] + map(f,L[1:])

def odd(x):
    return x % 2==1

def prime(n):
    if n < 2:
        return False
    possibleDivisors = range(2,n)
    # list(...) because filter is lazy in Python 3; also fixed the
    # misspelled possibleDivisiors
    divisors = list(filter(lambda X: n % X == 0, possibleDivisors))
    return len(divisors) == 0
