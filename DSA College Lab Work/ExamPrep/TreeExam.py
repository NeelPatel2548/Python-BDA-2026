class Node:
    def __init__(self,data):
        self.left = None
        self.right = None
        self.data = data

def insert(root, val):
    new = Node(val)
    maxV = val
    print("MAX: ",maxV)

    if root is None:
        root = new
        print("Inserted in Tree")
        return root

    if root.data > val:
        root.left = insert(root.left, val)
    else:
        root.   right = insert(root.right, val) 
    
    return root



def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" - > ")
        inorder(root.right)
    if root is None:
        return
root = None
root = insert(root, 10)
root = insert(root, 20)
root = insert(root, 30)
root = insert(root, 5)

inorder(root)