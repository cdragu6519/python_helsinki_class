# Defining a class to represent each node in tree and initializing the nodes
# ========================================================================


class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


# ========================================================================
# Building the tree
# ========================================================================


def build_tree(values):
    root = None
    for val in values:
        if root is None:
            root = Node(val)
        else:
            insert(root, val)
    return root


def insert(root, val):
    if val < root.data:
        if root.left is None:
            root.left = Node(val)
        else:
            insert(root.left, val)
    elif val > root.data:
        if root.right is None:
            root.right = Node(val)
        else:
            insert(root.right, val)


# ========================================================================
# Recursive search function that takes root ( top most node ) of current sub tree ( nodes below
# the acting root ) and the key # you're looking for
# ========================================================================


def search(root, key):
    # Base case: if the node is None, the key is not found
    if root is None:
        return None

    # If the key matches the current node's data, return the node
    if root.data == key:
        return root

    # If the key is less than the current node's data, search in the left subtree
    if key < root.data:
        return search(root.left, key)

    # Otherwise, search in the right subtree
    else:
        return search(root.right, key)


# ========================================================================
# Prints the tree using dashes and lines
# ========================================================================


def print_tree(root, prefix="", is_left=True):
    if root is not None:
        if root.right is not None:
            print_tree(root.right, prefix + ("│   " if is_left else "    "), False)
        print(prefix + ("└── " if is_left else "┌── ") + str(root.data))
        if root.left is not None:
            print_tree(root.left, prefix + ("    " if is_left else "│   "), True)


# ========================================================================
# Build the tree
# ========================================================================

values = [
    15,
    10,
    20,
    8,
    12,
    16,
    25,
    2500,
    62,
    34,
    3400,
]
root = build_tree(values)

# Search for 25
result = search(root, 25)
print(result.data)  # Output: 25

# Search for 100
result = search(root, 100)
print(result)  # Output: None

print_tree(root)
