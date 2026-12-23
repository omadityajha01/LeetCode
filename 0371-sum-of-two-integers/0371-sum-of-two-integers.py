class Solution(object):
    def getSum(self, a, b):
        MASK = 0xffffffff

        a &= MASK
        b &= MASK

        while b:
            c = ((a & b) << 1) & MASK
            a = (a ^ b) & MASK
            b = c 

        return a if a < 0x80000000 else ~(a ^ MASK)