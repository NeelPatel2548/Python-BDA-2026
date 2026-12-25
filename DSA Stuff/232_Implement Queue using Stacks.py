# 232. Implement Queue using Stacks

# Implement the MyQueue class:

    # void push(int x) Pushes element x to the back of the queue.
    # int pop() Removes the element from the front of the queue and returns it.
    # int peek() Returns the element at the front of the queue.
    # boolean empty() Returns true if the queue is empty, false otherwise.


class MyQueue(object):

    def __init__(self):
        self.input_stack = []
        self.output_stack = []

    def push(self, x):
        self.input_stack.append(x)

    def pop(self):
        if not self.output_stack:
            while self.input_stack:
                self.output_stack.append(self.input_stack.pop())

        return self.output_stack.pop()

    def peek(self):
        if not self.output_stack:
            while self.input_stack:
                self.output_stack.append(self.input_stack.pop())

        return self.output_stack[-1]

    def empty(self):
        return len(self.input_stack) == 0 and len(self.output_stack) == 0


# Your MyQueue object will be instantiated and called as such:
obj = MyQueue()
obj.push(10)
obj.push(20)
obj.push(30)
obj.push(40)
param_2 = obj.pop()
print(param_2, "popppp")
param_3 = obj.peek()
print(param_3, "Peeeek")
param_4 = obj.empty()