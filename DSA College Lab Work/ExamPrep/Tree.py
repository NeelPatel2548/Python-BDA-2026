class Node:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None

root = None

def insertTree(root, val):
    if root is None:
        return Node(val)

    if val > root.data:
        root.right = insertTree(root.right, val)
    else:
        root.left = insertTree(root.left, val)

    return root

def delete(root, val):
    if root is None:
        return None

    if val < root.data:
        root.left = delete(root.left, val)

    elif val > root.data:
        root.right = delete(root.right, val)

    else:
        # Case 1: No left child
        if root.left is None:
            return root.right

        # Case 2: No right child
        if root.right is None:
            return root.left

        # Case 3: Two children
        temp = root.right
        while temp.left:
            temp = temp.left

        root.data = temp.data
        root.right = delete(root.right, temp.data)

    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


root = insertTree(root, 45)
root = insertTree(root, 98)
root = insertTree(root, 10)
root = insertTree(root, 55)
root = insertTree(root, 48)
root = insertTree(root, 50)
inorder(root)

delete(root, 48)
print()

inorder(root)