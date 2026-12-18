class Solution:
    def countSubstrings(self, s: str) -> int:

        n = len(s)
        count = n

        for i in range(n):

            for j in range(1, n):
                if i-j >= 0 and i+j < n and s[i-j] == s[i+j]:
                    count += 1
                else:
                    break

            for j in range(n):
                if i-j >= 0 and i+j+1 < n and s[i-j] == s[i+j+1]:
                    count += 1
                else:
                    break

        return count