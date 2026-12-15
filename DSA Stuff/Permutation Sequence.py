
class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        nums = [str(i) for i in range(1, n + 1)]
        k -= 1
        result = ""
        print(nums)
        fact = 1
        
        for i in range(1, n):
            fact *= i

        while nums:
            index = k // fact
            result += nums.pop(index)

            k %= fact

            if nums:
                fact //= len(nums)

        return result

print(Solution().getPermutation(3,3))