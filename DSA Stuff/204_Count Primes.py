# Given an integer n, return the number of prime numbers that are strictly less than n.

# Example 1:

# Input: n = 10
# Output: 4
# Explanation: There are 4 prime numbers less than 10, they are 2, 3, 5, 7.
# Example 2:

# Input: n = 0
# Output: 0
# Example 3:

# Input: n = 1
# Output: 0

class Solution(object):
    def countPrimes(self, n):

        prime = [True] * n

        if n <= 2:
            return 0

        prime[0] = False
        prime[1] = False
        # Meaning: Check possible divisors from 2 up to the square root of n, including the integer square-root boundary.
        # Checks numbers from 2 up to √n because every composite number has at least one factor less than or equal to its square root.
        for i in range(2, int(n ** 0.5) + 1):

            if prime[i]:
                # it makes all multiplier false so, we dont have to check all
                for j in range(i * i, n, i):
                    prime[j] = False

        return sum(prime)


n = 10
print(Solution().countPrimes(n))