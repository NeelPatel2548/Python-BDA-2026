# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".

# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:

# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.


class Solution(object):
    def longestCommonPrefix(self, strs):

        left, right = 0,0
        if len(strs) < 2:
            return strs

        res = ""
        for i in range(0,len(max(strs, key=len))):
            if strs[0][i] == strs[1][i] == strs[2][i]:
                res += strs[0][i]
            else:
                break
        return res
        

# strs = ["flower", "flow", "flight"]
# strs = ["dog", "racecar", "car"]
strs = ["a"]
print(Solution().longestCommonPrefix(strs))



# ------------------------------------
class Solution(object):
    def longestCommonPrefix(self, strs):
        ans = strs[0]

        for word in strs:
            while not word.startswith(ans):
                ans = ans[:-1]

        return ans