# Chapter 7 — Trees and Huffman Coding

[Program](main.py) · [Portfolio](../README.md)

## Test Results

Both searches visited the same 11 files and folders. After `docs`, BFS went to the next folder, `media`. DFS went inside `docs` and found `notes.txt` first.

### Directory traversal

```text
Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css
```

### Finding the closest match

The tree had two spots labeled `target`. DFS went left and found a match at depth 3. BFS found the closer match on the right at depth 1.

```text
DFS found the target at depth 3:
True
BFS found the target at depth 1:
True
```

### Huffman coding

When I decoded the message, I got `huffman coding builds trees from frequencies` back exactly. The message went from 352 bits to 179 bits. That saved 173 bits before counting the space for the code table.

```text
Part 3: Mini Huffman coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ': 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table:
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**

   BFS is like searching a building one floor at a time. You check all the rooms on one floor before going to the next floor. DFS is like following one hallway as far as you can, then coming back to check the other hallways. Both methods search the same places, but in a different order.

2. **Why do frequent letters get shorter codes? Use your own code table.**

   Shorter codes for common letters save more bits because those letters are used more often. Huffman coding repeatedly combines the two lowest-frequency nodes, which tends to put rare letters deeper in the tree. In my code table, e appears 5 times and has the 3-bit code 011, while h appears once and has the 6-bit code 111100. The encoded message uses 179 bits instead of 352 bits. These counts do not include storing the tree or code table.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**

   No character's code is the beginning, or prefix, of another character's code. This is because characters are stored only at leaf nodes, which have no children. The decoder follows each bit until it reaches a leaf, records that character, and starts again at the root. It always knows where one code ends and the next begins.
