class Solution(object):

    def reverseString(self, s):
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

    def shortCut(self, s):
        s.reverse()
        print(s)
        return s


s = ["h", "e", "l", "l", "o"]

Solution().reverseString(s)
print(s)
Solution().shortCut(s)