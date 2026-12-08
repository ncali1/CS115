from cs115 import *
import math

#I pledge my honor that I have abided by the Stevens Honor System

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1) 

def add(x,y):
    return x+y

def mean(L):
    return sum(L) / len(L)

def div(k):
    return 42 % k == 0

def divides(n):
    def div(k):
        return n % k == 0
    return div

def prime(n):
    '''Returns True if n is prime: n > 1 and no number from 2 to n-1
    divides it. Uses divides(n) from above and map/reduce from cs115.
    (This function was missing.)'''
    if n < 2:
        return False
    return not reduce(lambda a, b: a or b, map(divides(n), range(2, n)), False)
    
