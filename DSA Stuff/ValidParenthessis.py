# class Solution:
#     def isValid(self,s) -> bool:
#         str = s
#         pair = {
#             '(' : ')',
#             '{' : '}',
#             '[' : ']'
#         }
#         stack= []       

#         if str[0] not in pair.keys():
#             return False
        
#         for i in range(len(str)):
#             if str[i] in pair.keys():
#                 stack.append(str[i])
#             elif str[i] in pair.values():
#                 if str[i] == pair[stack.pop()]:
#                     continue
#                 else:
#                     return False
#         return True            


class Solution:
    def isValid(self, s) -> bool:

        pair = {
            '(' : ')',
            '{' : '}',
            '[' : ']'
        }

        stack = []

        for i in range(len(s)):

            if s[i] in pair.keys():
                stack.append(s[i])

            elif s[i] in pair.values():

                if not stack:
                    return False

                if s[i] == pair[stack.pop()]:
                    continue
                else:
                    return False

        return len(stack) == 0


print(Solution().isValid(s='([}])'))

