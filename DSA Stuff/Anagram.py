# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

# Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.

class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):          # different lengths can never match
            return False
        di = {}
        for a, b in zip(s, t):
            di[a] = di.get(a, 0) + 1  # letter from s
            di[b] = di.get(b, 0) - 1  # letter from t
        return all(v == 0 for v in di.values())




str1 = "carIshere"
str2 = "hereiscar"


sol = Solution()
res = sol.isAnagram(str1,str2)
print(res)