# def merge(a):
#     if len(a) <= 1:
#         return a
#     mid = len(a)//2
#     l = merge(a[:mid])
#     r = merge(a[mid:])
#     res = []
#     while l and r:
#         res.append(l.pop(0) if l[0] < r[0] else r.pop(0))
#     return res + l + r

# a = [5, 2, 8, 1, 3]
# print(merge(a))

