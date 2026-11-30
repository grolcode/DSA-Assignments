# Algorithm for inserting a new node into a tree
# Algorithm: INSERT_NODE

#1 Start.
#2 Create a new node with the given value.
#3 If the tree is empty, make the new node the root.
#4 Compare the new value with the current node.
#5 If the value is smaller, move to the left child.
#6 If the value is greater, move to the right child.
#7 Repeat until an empty position is found.
#8 Insert the new node.
#9 Stop.

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Insert a new node
    def insert(self, root, value):
        if root is None:
            return Node(value)

        if value < root.data:
            root.left = self.insert(root.left, value)
        elif value > root.data:
            root.right = self.insert(root.right, value)

        return root

    # Find the smallest node
    def find_min(self, root):
        while root.left is not None:
            root = root.left
        return root

    # Delete a node
    def delete(self, root, value):
        if root is None:
            return None

        if value < root.data:
            root.left = self.delete(root.left, value)

        elif value > root.data:
            root.right = self.delete(root.right, value)

        else:
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            temp = self.find_min(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # Display the tree in sorted order
    def display(self, root):
        if root is not None:
            self.display(root.left)
            print(root.data, end=" ")
            self.display(root.right)


# Construct the tree
tree = BinarySearchTree()

values = [50, 30, 70, 20, 40, 60, 80]

for value in values:
    tree.root = tree.insert(tree.root, value)

print("Original Tree:")
tree.display(tree.root)

# Insert a new node
tree.root = tree.insert(tree.root, 35)

print("\nAfter Inserting 35:")
tree.display(tree.root)

# Delete a node
tree.root = tree.delete(tree.root, 30)

print("\nAfter Deleting 30:")
tree.display(tree.root)