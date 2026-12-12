"""
Lab: Out of Balance -- Binary Search Trees and Why Shape Matters
"""


class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# PART 1: Basic BST operations

def insert(root, value):
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root


def search(root, value):
    # Like binary search, we choose the smaller or larger side.
    # We follow child pointers instead of using array positions.
    comparisons = 0
    current = root

    while current is not None:
        comparisons += 1

        if value == current.value:
            return (True, comparisons)
        elif value < current.value:
            current = current.left
        else:
            current = current.right

    return (False, comparisons)


def height(root):
    if root is None:
        return 0

    return 1 + max(height(root.left), height(root.right))


def in_order(root, result=None):
    if result is None:
        result = []

    if root is None:
        return result

    in_order(root.left, result)
    result.append(root.value)
    in_order(root.right, result)

    return result


# PART 2: Compare tree shapes

def compare_bst_shapes():
    mixed_order = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
    sorted_order = sorted(mixed_order)
    largest_value = max(mixed_order)

    tree_a = None
    tree_b = None

    for value in mixed_order:
        tree_a = insert(tree_a, value)

    for value in sorted_order:
        tree_b = insert(tree_b, value)

    print("Tree A height:", height(tree_a))
    print("Tree B height:", height(tree_b))
    print("Tree A in-order:", in_order(tree_a))
    print("Tree B in-order:", in_order(tree_b))

    found_a, comparisons_a = search(tree_a, largest_value)
    found_b, comparisons_b = search(tree_b, largest_value)

    print("Tree A search comparisons for largest value:", comparisons_a)
    print("Tree B search comparisons for largest value:", comparisons_b)

    # Sorted input puts every new value on the right side.
    # The tree becomes a linked list, so searching can take O(n).
    return tree_a, tree_b


# PART 3: Rotations and AVL insertion

def balance_factor(node):
    if node is None:
        return 0

    return height(node.left) - height(node.right)


def rotate_right(node):
    # Before:       After:
    #     30            20
    #    /             /  \
    #   20            10  30
    #  /  \              /
    # 10  25            25
    pivot = node.left
    node.left = pivot.right
    pivot.right = node

    return pivot


def rotate_left(node):
    # Before:       After:
    # 10                20
    #   \              /  \
    #   20            10  30
    #  /  \             \
    # 15  30            15
    pivot = node.right
    node.right = pivot.left
    pivot.left = node

    return pivot


def rotate_left_right(node):
    node.left = rotate_left(node.left)
    return rotate_right(node)


def rotate_right_left(node):
    node.right = rotate_right(node.right)
    return rotate_left(node)


def avl_insert(root, value):
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)

    balance = balance_factor(root)

    # LL case
    if balance > 1 and value < root.left.value:
        return rotate_right(root)

    # RR case
    if balance < -1 and value > root.right.value:
        return rotate_left(root)

    # LR case
    if balance > 1 and value > root.left.value:
        return rotate_left_right(root)

    # RL case
    if balance < -1 and value < root.right.value:
        return rotate_right_left(root)

    return root


def avl_demo():
    sorted_order = sorted([50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65])
    avl_root = None

    for value in sorted_order:
        avl_root = avl_insert(avl_root, value)

    print("AVL tree height after sorted insertion:", height(avl_root))

    # The sorted plain BST has height 12.
    # The AVL tree has height 4.


# REFLECTION

def print_reflection():
    # Sorted array: search O(log n), insert O(n).
    # Linked list: search O(n), insert O(1) at a known position.
    # Finding a position in a linked list can take O(n).
    # Balanced BST: search O(log n), insert O(log n) when heights
    # are maintained efficiently. This lab recomputes heights,
    # so its AVL insertion can take O(n).
    # A tree index allows fast searches and updates without shifting
    # many entries, which would be needed in a sorted array.
    print("See comments above for the reflection table.")


def main():
    print("=== PART 1: Basic BST operations ===")

    root = None
    starter_values = [50, 30, 70, 20, 40]

    for v in starter_values:
        root = insert(root, v)

    print(in_order(root))
    print(height(root))

    found, comparisons = search(root, 40)
    print(found)
    print(comparisons)

    print("=== PART 2: Same values, different insertion order ===")
    compare_bst_shapes()

    print("=== PART 3: AVL rotations fix the shape ===")
    avl_demo()

    print("=== REFLECTION ===")
    print_reflection()


if __name__ == "__main__":
    main()