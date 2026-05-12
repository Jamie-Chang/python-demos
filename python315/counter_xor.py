from collections import Counter


c = Counter(a=3, b=1)
d = Counter(a=1, b=2)
print(f"{c + d = }")  # add two counters together:  c[x] + d[x]
print(f"{c - d = }")  # subtract (keeping only positive counts)
print(f"{c & d = }")  # intersection:  min(c[x], d[x])
print(f"{c | d = }")  # union:  max(c[x], d[x])
print(f"{c == d = }")  # equality:  c[x] == d[x]
print(f"{c <= d = }")  # inclusion:  c[x] <= d[x]
print(f"{c ^ d = }")
