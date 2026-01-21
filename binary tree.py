# Node class for binary tree
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# In-order: Left → Root → Right
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Pre-order: Root → Left → Right
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Post-order: Left → Right → Root
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Function to calculate height of tree
def height(root):
    if root is None:
        return 0
    return max(height(root.left), height(root.right)) + 1


# Create the binary tree (minor value changes only)
root = Node(11)
root.left = Node(6)
root.right = Node(15)
root.left.left = Node(3)
root.left.right = Node(8)
root.right.left = Node(12)
root.right.right = Node(18)


# Perform traversals
print("In-order traversal:")
inorder(root)

print("\nPre-order traversal:")
preorder(root)

print("\nPost-order traversal:")
postorder(root)

# Calculate height
print("\nHeight of tree:", height(root))