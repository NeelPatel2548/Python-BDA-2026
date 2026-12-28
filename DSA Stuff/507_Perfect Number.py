# 507. Perfect Number

# A perfect number is a positive integer that is equal to the sum of its positive divisors, excluding the number itself. A divisor of an integer x is an integer that can divide x evenly.
# Given an integer n, return true if n is a perfect number, otherwise return false.

# Example 1:

# Input: num = 28
# Output: true
# Explanation: 28 = 1 + 2 + 4 + 7 + 14
# 1, 2, 4, 7, and 14 are all divisors of 28.


class Solution(object):
    def checkPerfectNumber(self, num):
        if num <= 1:
            return False

        total = 1  # 1 is always a proper divisor

        # Check divisors only up to sqrt(num)
        for i in range(2, int(num ** 0.5) + 1):

            if num % i == 0:
                total += i  # Add divisor

                # Add paired divisor, avoid duplicate for perfect squares
                if i != num // i:
                    total += num // i

        # Perfect number: sum of proper divisors == num
        return total == num


num = 28
Solution().checkPerfectNumber(num)