
class Solution(object):
    def evalRPN(self, tokens):
        stack = []

        for i in tokens:
            if i == "+":
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)

            elif i == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)

            elif i == "*":
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)

            elif i == "/":
                b = stack.pop()
                a = stack.pop()

                res = abs(a) // abs(b)

                if (a < 0) != (b < 0):
                    res = -res

                stack.append(res)

            else:
                stack.append(int(i))

        return stack.pop()



tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]

print("Answer:", Solution().evalRPN(tokens))
