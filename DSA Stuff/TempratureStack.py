class Solution(object):
    def dailyTemperatures(self, temperatures):
       
       res = [0] * len(temperatures)
       stack = []

       for i, d in enumerate(temperatures):
           while stack and d > stack[-1][1]:
              stackT, stackD = stack.pop()
              res[stackT] = (i - stackT)
           stack.append([i,d])
       return res

sol = Solution()
print(sol.dailyTemperatures([30,40,50,60,10,51,70]))