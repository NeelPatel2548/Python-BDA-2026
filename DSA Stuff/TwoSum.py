class Solution:
    def twoSum(self, nums, target):

        hashmap = {}

        for i, num in enumerate(nums):

            diff = target - num

            if diff in hashmap:
                return [hashmap[diff], i]

            hashmap[num] = i


# list = [11,15,2,2,7]
list = [3,2,3]
print(Solution().twoSum(list,target=6))