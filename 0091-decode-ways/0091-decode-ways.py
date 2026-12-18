
class Solution:
    def numDecodings(self, s: str) -> int:

        length = len(s)
        dp = [0] * (length + 1)

        dp[0] = 1

        if s[0] == '0':
            return 0

        dp[1] = 1

        for i in range(2, length + 1):

            
            if s[i - 1] != '0':
                dp[i] += dp[i - 1]

            
            two_digit_number = int(s[i - 2:i])

            if 10 <= two_digit_number <= 26:
                dp[i] += dp[i - 2]

        return dp[length]
