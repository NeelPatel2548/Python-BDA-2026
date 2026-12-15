# # Given an array of N integers, find the LCM of all elements.
# # class Solution:
# #     def findLCM(self, arr):
# #         lcm = arr[0]

# #         for i in range(1, len(arr)):
# #             a = lcm
# #             b = arr[i]

# #             while b:
# #                 a, b = b, a % b

# #             lcm = (lcm * arr[i]) // a

# #         return lcm


# # print(Solution().findLCM([4, 6, 8, 12]))



# # Given a very large number as a string and an integer m, find the remainder when that number is divided by m.

# class Solution:
#     def remFind(self, s):
#        rev = 0
#        if s[0] == '-':
           
#        for i in s:
#            last = z % 10
#            rev = rev * 10 + last
#            z //= 10
        
#            print(last, rev)
#        print(rev)
# N = "-120"

# print(Solution().remFind(N))
