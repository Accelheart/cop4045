# Lance Van
# 2A
from h4_p1_Lance_Van import rnd_gen
from itertools import islice, filterfalse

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

for i in range(5):
    print(next(gen))

# 2B
filtered = filterfalse(
    lambda t: t[0] + t[1] < 6,
    gen_rndup(10)
)
result = islice(filtered,8)
print(list(result))

# 2C
gen_a = ( x % 101 for x in rnd_gen(1,-1))
gen_b = ( x % 101 for x in rnd_gen(2,-1))
pairs = zip(gen_a, gen_b)

filtered = ((a,b) for a,b in pairs if a <= b)
for pair in islice(filtered,8):
    print(pair)
