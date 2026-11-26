cap = 5
array = [None] * 5
rear = -1
front = -1

def insQueue(value):
    global cap, array,rear, front

    if front == ((rear + 1) % cap):
        print("Queue is Full for:", value)
        return

    if rear == -1 and front == -1:
        rear += 1
        front += 1

        array[rear] = value
        return

    rear = (rear + 1) % cap
    array[rear] = value

def display():
    print("Queue: ", array)

def delQueue():
    global cap, array,rear, front

    if front == -1:
        print("Queue is Empty")
        return

    print("Deleted Value:", array[front])
    array[front] = None
    front = (front + 1) % cap






insQueue(10),insQueue(20),insQueue(30),insQueue(40),insQueue(50),insQueue(60),insQueue(70)
display()
delQueue()
display()
delQueue()
display()
delQueue()
insQueue(60),insQueue(70)
display()