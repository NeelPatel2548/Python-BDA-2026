def quick(a):
    if len(a) <= 1:
        return a
    p = a[len(a)//2]
    l = [x for x in a if x < p]
    m = [x for x in a if x == p]
    r = [x for x in a if x > p]
    return quick(l) + m + quick(r)

a = [5, 2, 8, 1, 3]
print(quick(a))



