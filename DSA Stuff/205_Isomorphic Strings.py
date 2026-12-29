# Given two strings s and t, determine if they are isomorphic.

# Two strings s and t are isomorphic if the characters in s can be replaced to get t.

# All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

# Example 1:

# Input: s = "egg", t = "add"
# Output: true

# Explanation: The strings s and t can be made identical by:
# Mapping 'e' to 'a'.
# Mapping 'g' to 'd'.

# Example 2:
# Input: s = "f11", t = "b23"
# Output: false
# Explanation: The strings s and t can not be made identical as '1' needs to be mapped to both '2' and '3'.

# Example 3:
# Input: s = "paper", t = "title"
# Output: true


class Solution(object):
    def isIsomorphic(self, s, t):

        has = {}
        tas = {}

        for i in range(len(s)):

            if s[i] in has and has[s[i]] != t[i]:
                return False

            if t[i] in tas and tas[t[i]] != s[i]:
                return False

            has[s[i]] = t[i]
            tas[t[i]] = s[i]

        return True

s = "paper"
t = "title"

print(Solution().isIsomorphic(s,t))


# ---------------------------------------- Using 1 - Dic ans 1 - List -------------------------------------
# class Solution(object):
#     def isIsomorphic(self, s, t):
#         """
#         :type s: str
#         :type t: str
#         :rtype: bool
#         """
#         if len(s)!=len(t):
#             return False

#         dict1 = dict()
#         seen = set()
#         for i, ch in enumerate(s):
#             if ch not in dict1:
#                 if t[i] in seen:
#                     return False
#                 dict1[ch] = t[i]
#                 seen.add(t[i])
#             else:
#                 if dict1[ch]!=t[i]:
#                     return False 

#         return True