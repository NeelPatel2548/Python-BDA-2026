class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        A, B = nums1, nums2

        if len(A) > len(B):
            A, B = B, A

        m, n = len(A), len(B)
        l, r = 0, m

        while l <= r:
            i = (l + r) // 2
            j = (m + n + 1) // 2 - i

            a = A[i-1] if i else float('-inf')
            b = A[i] if i < m else float('inf')
            c = B[j-1] if j else float('-inf')
            d = B[j] if j < n else float('inf')

            if a <= d and c <= b:
                if (m+n) % 2:
                    return max(a, c)
                return (max(a,c) + min(b,d)) / 2

            if a > d:
                r = i - 1
            else:
                l = i + 1


print(Solution().findMedianSortedArrays([1,9,3],[2,4,8]))




# class Solution:
#     def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
#         # Always binary search on the smaller array so time is O(log(min(m, n)))
#         if len(nums1) > len(nums2):
#             nums1, nums2 = nums2, nums1

#         m, n = len(nums1), len(nums2)
#         total_left = (m + n + 1) // 2  # Number of elements needed on the left half
#         low, high = 0, m

#         while low <= high:
#             i = (low + high) // 2       # Elements taken from nums1 into left half
#             j = total_left - i          # Remaining elements taken from nums2 into left half

#             # Boundary values around the cut (use -inf / +inf when a side is empty)
#             nums1_left  = nums1[i - 1] if i > 0 else float("-inf")
#             nums1_right = nums1[i]     if i < m else float("inf")
#             nums2_left  = nums2[j - 1] if j > 0 else float("-inf")
#             nums2_right = nums2[j]     if j < n else float("inf")

#             # Valid partition: every element on the left <= every element on the right
#             if nums1_left <= nums2_right and nums2_left <= nums1_right:
#                 if (m + n) % 2 == 1:
#                     return float(max(nums1_left, nums2_left))
#                 return (max(nums1_left, nums2_left) + min(nums1_right, nums2_right)) / 2.0

#             elif nums1_left > nums2_right:
#                 # Took too many elements from nums1 -> move cut left
#                 high = i - 1
#             else:
#                 # Took too few elements from nums1 -> move cut right
#                 low = i + 1