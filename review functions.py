def collatz(n):
    print(n, end=' ')
    if n == 1:
        return
    if n % 2 == 0:
        collatz(n//2)
    else:
        collatz(3 * n + 1)

def splitter(x):
    if x > 0:
        print(x, end= ' ')
        splitter(x // 2)
        splitter(x // 2)

def mystery(x, y):
    if y == 0:
        return 1
    if y == 1:
        return x
    if y % 2 == 0:
        return 1 * mystery(x * x, y // 2)

    return x * mystery(x * x, y // 2)

def col_rev(lst):
    if lst == []:
        return []
    if isinstance(lst[0], list):
        return col_rev(lst[1:]) + [col_rev(lst[0])]  # keep the reversed sublist as one element
    return col_rev(lst[1:]) + [lst[0]]

def keep_small_and_square(values, thresold):
    # list(...) because map/filter return lazy iterators in Python 3
    return list(map(lambda x: x * x, filter(lambda x: x * x < thresold, values)))

def collapse(lst):
    if lst ==[]:
        return []
    if isinstance(lst[0], list):
        return collapse(lst[0]) + collapse(lst[1:])
    return [lst[0]] + collapse(lst[1:])

# Renamed from "mystery": a second function with the same name replaced
# the mystery(x, y) above. Returns the index of n in L, or None if absent.
def mystery2(n, L):
    if L == []:
        return None
    if n == L[0]:
        return 0
    rest = mystery2(n, L[1:])  # was myst(L[1:]): wrong name, missing n
    return None if rest is None else 1 + rest

