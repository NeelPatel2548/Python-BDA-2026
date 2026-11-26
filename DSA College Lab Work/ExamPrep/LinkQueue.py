class Node:
    def __init__(self,data):
        self.data = data
        self.next = None


head = None

def insertBeg(val):
    global head
    new = Node(val)

    if head is None:
        head = new
        print("Insertion of", val, "succesfull at HEAD")
        return
    
    new.next = head
    head = new 
    print("Insertion of", val, "succesfull")

def display():
    global head
    temp = head

    if head is None:
        print("List is Empty")
        return

    while temp is not None:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("None")

def delEnd():
    global head
    temp = head
    if head is None:
        print("List is Empty")
        return

    while temp is not None:
        if temp.next.next == None:
            temp.next = None
            return
        temp = temp.next


print("1. Enqueue\n2. Dequeue\n3. Display\n4. Exit")
while True:
    ch = input("Enter your choice: ")
    if ch == "1":
        val = input("Enter value to insert: ")
        insertBeg(val)
    elif ch == "2":
        delEnd()
    elif ch == "3":
        display()
    elif ch == "4":
        break
    else:
        print("Invalid choice")