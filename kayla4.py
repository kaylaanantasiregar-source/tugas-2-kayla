class TreeNode:
    def __init__(self, data):
        self.left = None
        self.right = None
        self.data = data

root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)

print("Root:", root.data)
print("Left child:", root.left.data)
print("Right child:", root.right.data)