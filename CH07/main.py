from collections import deque
import heapq


# PART 1: Directory traversal

class DirNode:
    def __init__(self, name, children=None):
        self.name = name
        self.children = children if children is not None else []


def build_sample_directory():
    file1 = DirNode("notes.txt")
    file2 = DirNode("todo.txt")
    file3 = DirNode("photo.png")
    file4 = DirNode("song.mp3")
    file5 = DirNode("draft.docx")
    file6 = DirNode("index.html")
    file7 = DirNode("style.css")

    docs = DirNode("docs", [file1, file2, file5])
    media = DirNode("media", [file3, file4])
    web = DirNode("web", [file6, file7])

    return DirNode("root", [docs, media, web])


def print_names_bfs(start_dir):
    if start_dir is None:
        return

    queue = deque([start_dir])

    # No searched set is needed because following child links
    # in this tree cannot revisit a node. There are no cycles,
    # and each non-root node has exactly one parent.
    while queue:
        current = queue.popleft()
        print(current.name)

        for child in current.children:
            queue.append(child)


def print_names_dfs(start_dir):
    if start_dir is None:
        return

    print(start_dir.name)

    for child in start_dir.children:
        print_names_dfs(child)


# PART 2: DFS versus BFS shortest path

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_mango_tree():
    left_leaf = TreeNode("target")
    left_level2 = TreeNode("L2", left=left_leaf)
    left_level1 = TreeNode("L1", left=left_level2)

    right_leaf = TreeNode("target")

    return TreeNode("root", left=left_level1, right=right_leaf)


def dfs_search(root, target):
    if root is None:
        return None

    if root.value == target:
        return root

    result = dfs_search(root.left, target)

    if result is not None:
        return result

    return dfs_search(root.right, target)


def bfs_search(root, target):
    queue = deque([root]) if root is not None else deque()

    while queue:
        current = queue.popleft()

        if current.value == target:
            return current

        if current.left is not None:
            queue.append(current.left)

        if current.right is not None:
            queue.append(current.right)

    return None


# PART 3: Huffman coding

class HuffmanNode:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def count_frequencies(text):
    freq_dict = {}

    for char in text:
        freq_dict[char] = freq_dict.get(char, 0) + 1

    return freq_dict


def build_huffman_tree(freq_dict):
    heap = []

    for char, freq in freq_dict.items():
        heapq.heappush(heap, HuffmanNode(freq, char))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        parent = HuffmanNode(
            left.freq + right.freq,
            left=left,
            right=right
        )

        heapq.heappush(heap, parent)

    return heap[0] if heap else None


def generate_codes(root):
    codes = {}

    def helper(node, path):
        if node is None:
            return

        if node.char is not None:
            codes[node.char] = path or "0"
            return

        helper(node.left, path + "0")
        helper(node.right, path + "1")

    helper(root, "")
    return codes


def huffman_encode(text, codes):
    encoded = ""

    for char in text:
        encoded += codes[char]

    return encoded


def huffman_decode(encoded, root):
    if root is None:
        if encoded:
            raise ValueError("Cannot decode without a tree.")
        return ""

    # Handle text containing only one unique character.
    if root.char is not None:
        if any(bit != "0" for bit in encoded):
            raise ValueError("Invalid single-character code.")
        return root.char * len(encoded)

    decoded = ""
    current = root

    for bit in encoded:
        if bit == "0":
            current = current.left
        elif bit == "1":
            current = current.right
        else:
            raise ValueError("Only binary digits are allowed.")

        if current is None:
            raise ValueError("Invalid encoded path.")

        if current.char is not None:
            decoded += current.char
            current = root

    if current is not root:
        raise ValueError("Incomplete character code.")

    return decoded


# Run all three parts.

if __name__ == "__main__":
    print("Part 1: Directory traversal")
    sample_root = build_sample_directory()

    print("BFS order:")
    print_names_bfs(sample_root)

    print("DFS order:")
    print_names_dfs(sample_root)

    # BFS visits one level at a time.
    # DFS finishes one branch before moving to the next.
    # Both visit the same nodes in different orders.
    # A searched set is unnecessary here because child links
    # cannot lead back to an already visited node.

    print("Part 2: DFS vs BFS shortest path counterexample")
    mango_root = build_mango_tree()

    dfs_result = dfs_search(mango_root, "target")
    bfs_result = bfs_search(mango_root, "target")

    print("DFS found target node:")
    print(dfs_result)

    print("BFS found target node:")
    print(bfs_result)

    # These checks show which target each search found.
    print("DFS found the target at depth 3:")
    print(dfs_result is mango_root.left.left.left)

    print("BFS found the target at depth 1:")
    print(bfs_result is mango_root.right)

    print("Part 3: Mini Huffman coding")
    sample_text = "huffman coding builds trees from frequencies"

    freqs = count_frequencies(sample_text)
    print("Character frequencies:")
    print(freqs)

    huffman_root = build_huffman_tree(freqs)
    codes = generate_codes(huffman_root)

    print("Code table:")
    print(codes)

    encoded_text = huffman_encode(sample_text, codes)
    print("Encoded bitstring:")
    print(encoded_text)

    decoded_text = huffman_decode(encoded_text, huffman_root)
    print("Decoded text:")
    print(decoded_text)

    print("Round trip matches original:")
    print(decoded_text == sample_text)

    fixed_width_bits = 8 * len(sample_text)
    compressed_bits = len(encoded_text)

    # Huffman repeatedly combines the least frequent nodes.
    # Frequent characters tend to get shorter codes.
    # This reduces the total bits used for the message.
    # These counts exclude storage for the tree or code table.

    print("Fixed-width bit count (8 times length of string):")
    print(fixed_width_bits)

    print("Compressed bit count:")
    print(compressed_bits)