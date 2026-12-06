# Lance Van Z23504457
# Part 1 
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
    
    
