capacity = 5
array = [None] * 5
top = -1

def insert(value):
    global top, array, capacity
    if top == capacity - 1:
        print("Stack is full for: ", value)
        return
    
    top += 1
    array[top] = value

def delete():
    global top, array, capacity

    if top == -1:
        print("Array underflow")
        return

    print("Pop element: ",array[top])
    array[top] = None
    top -= 1    



def display():
    print("Current Stack: ", array)
    



insert(value=10)
insert(value=20)
insert(value=30)
display()
delete()
delete()
display()