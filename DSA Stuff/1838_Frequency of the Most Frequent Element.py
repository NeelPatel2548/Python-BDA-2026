# class Solution(object):
#     def maxFrequency(self, nums, k):
#         nums.sort()

#         left = 0
#         right = 0
#         ans = 0

#         while right < len(nums):

#             total = sum(nums[left:right+1])

#             if nums[right] * (right - left + 1) <= total + k:
#                 ans = max(ans, right - left + 1)
#                 right += 1
#             else:
#                 left += 1

#         return ans



# --------------------Optimized Sol --------------------------  

class Solution(object):
    def maxFrequency(self, nums, k):
        nums.sort()

        left = 0
        total = 0
        ans = 0

        for right in range(len(nums)):
            total += nums[right]

            while nums[right] * (right - left + 1) > total + k:
                total -= nums[left]
                left += 1

            ans = max(ans, right - left + 1)

        return ans


nums = [1,1,1,2,2,4]
k = 5

print(Solution().maxFrequency(nums, k))