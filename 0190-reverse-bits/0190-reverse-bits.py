class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        num = n
        
        for i in range(32):
            last = num % 2
            num = num >> 1
            res = (res << 1) | last 

        return res