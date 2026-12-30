# 1752. Check if Array Is Sorted and Rotated
# Given an array nums, return true if the array was originally sorted in non-decreasing order, then rotated some number of positions (including zero). Otherwise, return false.
# There may be duplicates in the original array.
# Note: An array A rotated by x positions results in an array B of the same length such that B[i] == A[(i+x) % A.length] for every valid index 

# Example 1:

# Input: nums = [3,4,5,1,2]
# Output: true
# Explanation: [1,2,3,4,5] is the original sorted array.
# You can rotate the array by x = 2 positions to begin on the element of value 3: [3,4,5,1,2].

# Example 2:

# Input: nums = [2,1,3,4]
# Output: false
# Explanation: There is no sorted array once rotated that can make nums.

# Example 3:

# Input: nums = [1,2,3]
# Output: true
# Explanation: [1,2,3] is the original sorted array.
# You can rotate the array by x = 0 positions (i.e. no rotation) to make nums.


class Solution(object):
    def check(self, nums):

        count = 0
        n = len(nums)

        for i in range(n):
# DSA takeaway: Whenever a problem involves a rotated sorted array, remember to check the circular boundary using modulo % n.
            if nums[i] > nums[(i + 1) % n]:
                count += 1

        return count <= 1 
       
# nums = [2, 1, 3, 4]
nums = [3, 4, 5, 1, 2]
print(Solution().check(nums))


# 1. Main concept
# We need to check whether an array is:
    # 1. Sorted in ascending order.
    # 2. Rotated any number of times (including zero).
# Key observation: In a sorted and rotated array, there can be at most ONE position where the current element is greater than the next element.

# if nums[i] > nums[(i + 1) % n]:
#                 count += 1
# If the current element is greater than the next element, increment count.
# Why (i + 1) % n: It helps us compare the last element with the first element.

# DSA takeaway: Whenever a problem involves a rotated sorted array, remember to check the circular boundary using modulo % n.


# Time : O(n)
# Space:  O(1)