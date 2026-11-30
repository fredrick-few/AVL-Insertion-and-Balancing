# AVL TREE INSERTION AND BALANCING

# 1. Create a Node class
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

# 2. Function to get the height of a node
def get_height(node):
    if node is None:
        return 0
    return node.height

# 3. Function to calculate balance factor
def get_balance(node):
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)

# 4. Right Rotation (LL Case)
def right_rotate(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    y.height = 1 + max(get_height(y.left),
                       get_height(y.right))

    x.height = 1 + max(get_height(x.left),
                       get_height(x.right))

    return x

# 5. Left Rotation (RR Case)
def left_rotate(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    x.height = 1 + max(get_height(x.left),
                       get_height(x.right))

    y.height = 1 + max(get_height(y.left),
                       get_height(y.right))

    return y

# 6. Function to insert elements into AVL Tree
def insert(root, key):
    # Perform normal BST insertion
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    # Update height of the node
    root.height = 1 + max(get_height(root.left),
                          get_height(root.right))

    # Calculate balance factor
    balance = get_balance(root)

    # LL Case
    if balance > 1 and key < root.left.key:
        return right_rotate(root)

    # RR Case
    if balance < -1 and key > root.right.key:
        return left_rotate(root)

    # LR Case
    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # RL Case
    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root

# 7. Function to display AVL Tree with balance factors
def display_tree(root, level=0, prefix="Root: "):
    if root is not None:
        bf = get_balance(root)
        print(" " * (level * 4) + prefix + f"{root.key} (BF={bf})")
        display_tree(root.left, level + 1, "L--- ")
        display_tree(root.right, level + 1, "R--- ")

# 8. Inorder traversal
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)

# 9. Verify entire tree is balanced
def is_balanced(root):
    if root is None:
        return True
    if abs(get_balance(root)) > 1:
        return False
    return is_balanced(root.left) and is_balanced(root.right)

# 10. Main Program
if __name__ == "__main__":
    root = None

    # Given elements
    elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]

    # Insert the given elements
    for value in elements:
        root = insert(root, value)

    # Insert additional element 44
    root = insert(root, 44)

    # Display final AVL Tree
    print("AVL TREE AFTER INSERTION AND BALANCING")
    print("======================================")
    display_tree(root)

    print("\nInorder Traversal:")
    inorder(root)

    print(f"\n\nTree Balanced: {is_balanced(root)}")