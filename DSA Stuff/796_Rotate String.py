# Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.
# A shift on s consists of moving the leftmost character of s to the rightmost position.

# For example, if s = "abcde", then it will be "bcdea" after one shift.
 
# Example 1:

# Input: s = "abcde", goal = "cdeab"
# Output: true
# Explanation: Rotating s to the left by 2 positions moves "ab" to the end, resulting in "cdeab", which is equal to goal.

# Example 2:

# Input: s = "abcde", goal = "abced"
# Output: false
# Explanation: No sequence of rotations of s can produce "abced". The characters appear in a different relative order, so goal is not a rotation of s.




class Solution(object):
    def rotateString(self, s, goal):
      
        for i in range(len(s)):
            if s == goal:
                return True
            s = s[1:] + s[0]

        return False                


# return len(s) == len(goal) and goal in (s + s)



s = "abcde"
goal = "cdeab"

print(Solution().rotateString(s,goal))