# Lance Van
# 2A
from h4_p1_Lance_Van import rnd_gen
from itertools import islice, filterfalse
from functools import reduce

def gen_rndup(m: int):
    rnd = rnd_gen(1,-1)
    while True:
        a = next(rnd) % m 
        b = next(rnd) % m
        if a > b:
            temp = a
            a = b 
            b = temp
        yield (a,b)

gen = gen_rndup(10)
print("2A")
for i in range(5):
    print(next(gen))

# 2B
filtered = filterfalse(
    lambda t: t[0] + t[1] < 6,
    gen_rndup(10)
)
result = islice(filtered,8)
print("2B")
print(list(result))

# 2C
gen_a = ( x % 101 for x in rnd_gen(1,-1))
gen_b = ( x % 101 for x in rnd_gen(2,-1))
pairs = zip(gen_a, gen_b)

filtered = ((a,b) for a,b in pairs if a <= b)
print("2C")
for pair in islice(filtered,8):
    print(pair)

# 2D
mapped = map(
    lambda x: x % 101,
    rnd_gen(1,-1),
)
filtered = filter(
    lambda x: x % 13 == 0,
    mapped
)
result = islice(filtered, 10)
print("2D")
print(list(result))

# 2E
filtered = filter(
    lambda t: t[0] + t[1] >= 5,
    gen_rndup(10)
)
tuples = list(islice(filtered, 10))

first = map(lambda t: t[0], tuples)
second = map(lambda t: t[1], tuples)

sum_a = reduce(lambda a, b: a+b, first)
sum_b = reduce(lambda a, b: a+b, second)
print("2E")
print((sum_a, sum_b))