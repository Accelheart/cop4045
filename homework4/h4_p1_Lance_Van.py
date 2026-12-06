# Lance Van Z23504457
# Part A

class RndSeq:
    def __init__(self, x0: int, n: int):
        self.x = x0
        self.n = n
        self.m = 2 ** 32
        self.a = 22695477
        self.c = 1
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration

        self.x = (self.a * self.x + self.c) % self.m
        self.count += 1
        return self.x

"""
print("Test 1")
rnd = RndSeq(1, 10)
print(list(rnd))

print("Test 2")
rnd = RndSeq(1, 2)
it = iter(rnd)
try:
    print(next(it))
    print(next(it))
    print(next(it))
except StopIteration:
    print("StopIteration")
"""

# Part B
def rnd_gen(x0: int, n: int):
    x = x0
    m = 2 ** 32
    a = 22695477
    c = 1
    count = 0
    while n < 0 or count < n: 
        x = (a * x + c) % m
        count += 1 
        yield x 
"""
print(list(rnd_gen(1,3)))
"""

def main():
    iterator_list = list(RndSeq(2,10))
    generator_list = list(rnd_gen(2,10))

    print(iterator_list)
    print(generator_list)
    print(iterator_list == generator_list)

if __name__ == "__main__":
    main()


