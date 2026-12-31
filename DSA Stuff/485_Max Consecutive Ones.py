# 485. Max Consecutive Ones

# Given a binary array nums, return the maximum number of consecutive 1's in the array.

# Example 1:
# Input: nums = [1,1,0,1,1,1]
# Output: 3
# Explanation: The first two digits or the last three digits are consecutive 1s. The maximum number of consecutive 1s is 3.

# Example 2:
# Input: nums = [1,0,1,1,0,1]
# Output: 2


class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        left, right, res = 0,0,0

        if not nums:
            return 0
        
        while right < len(nums):

            if nums[right] == 1:
                right += 1
                res = max(res, right - left)
            else:
                right += 1
                left = right
        return res 

# -------- less variable same time ----------
# class Solution:
#     def findMaxConsecutiveOnes(self, nums):
#         cnt = 0
#         maxx = 0

#         for num in nums:
#             if num == 1:
#                 cnt += 1
#             else:
#                 maxx = max(maxx, cnt)
#                 cnt = 0

#         return max(maxx, cnt)




nums = [1, 0, 1, 1, 0, 1]
# nums = [1, 1, 0, 1, 1, 1, 0]

print(Solution().findMaxConsecutiveOnes(nums))
        