# 169. Majority Element

# Given an array nums of size n, return the majority element.
# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

# Example 1:
# Input: nums = [3,2,3]
# Output: 3

# Example 2:

# Input: nums = [2,2,1,1,1,2,2]
# Output: 2
 
# Constraints:
# n == nums.length
# 1 <= n <= 5 * 104
# -109 <= nums[i] <= 109
# The input is generated such that a majority element will exist in the array.
 
# Follow-up: Could you solve the problem in linear time and in O(1) space?


class Solution(object):
    def majorityElement(self, nums):

        freq = {}

        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        return max(freq)


nums = [2, 2, 1, 1, 1, 2, 2]
print(Solution().majorityElement(nums))

# -------------------------------- optimal sol: Boyer-Moore Voting Algorithm :: time -- O(n) ------------------------------
# class Solution(object):
#     def majorityElement(self, nums):

#         candidate = None
#         count = 0

#         for i in nums:

#             if count == 0:
#                 candidate = i

#             if candidate == i:
#                 count += 1
#             else:
#                 count -= 1

#         return candidate


# ----------------------------------------- time: O(nlog n) ----------------------------    
# class Solution(object):
#     def majorityElement(self, nums):
#         nums.sort()
#         return nums[len(nums)//2]
        