# Q1. Last Digit of Power -  Given two integers a and b, find the last digit of \(a^b\) without calculating the complete power.

class Solution:
    def power(self, a, b):
        ans = 1
        for i in range(b):
            ans = (ans * a) % 10
            print(ans)
        return ans

print(Solution().power(7, 256))

