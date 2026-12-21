class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        t = 0
        adults = numAdults
        kids = numChildren + 1
        while True:
            c = min(kids, 8 + max(0, 4 - adults))
            a = min(adults, 4 + max(0, 8 - kids))
            if c >= kids:
                return t
            kids -= c
            adults -= a
            t += 5