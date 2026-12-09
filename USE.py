#ШАБЛОН 1 НОМЕРА
from itertools import *

tab = "38 468 157 26 378 247 356 125".split()
pic = "ab ac af bc bd cg de dh eh fg fh".split()

print(*range(1, 9))

for var in permutations('abcdefgh'):
    if all(str(var.index(x) + 1) in tab[var.index(y)] for x, y in pic):
        print(*var)

# ШАБЛОН 2 НОМЕРА
print("x y z w")
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                if (x <= y) or not(not z or w):
                    print(x, y, z, w)
