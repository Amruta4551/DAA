# Q2. Write a program to implement Huffman Encoding using a greedy strategy.
# INPUT:--
# Program to implement Huffman Encoding
# using Greedy Strategy

import heapq

# Node class for Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Comparison method for priority queue
    def __lt__(self, other):
        return self.freq < other.freq


# Function to generate Huffman Codes
def generate_codes(root, code="", codes={}):
    if root is None:
        return

    # Leaf node
    if root.char is not None:
        codes[root.char] = code
        return

    generate_codes(root.left, code + "0", codes)
    generate_codes(root.right, code + "1", codes)


# Function to perform Huffman Encoding
def huffman_encoding(text):

    # Count frequency of each character
    frequency = {}

    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    print("\nCharacter Frequencies:")
    for char, freq in frequency.items():
        print(char, ":", freq)

    # Create a priority queue
    heap = []

    for char, freq in frequency.items():
        node = Node(char, freq)
        heapq.heappush(heap, node)

    # Build Huffman Tree
    while len(heap) > 1:

        # Select two nodes with minimum frequency
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        # Create a new internal node
        new_node = Node(None, left.freq + right.freq)
        new_node.left = left
        new_node.right = right

        heapq.heappush(heap, new_node)

    # Root of Huffman Tree
    root = heap[0]

    # Generate Huffman Codes
    codes = {}
    generate_codes(root, "", codes)

    print("\nHuffman Codes:")
    for char, code in codes.items():
        print(char, ":", code)

    # Encode the input text
    encoded_text = ""

    for char in text:
        encoded_text += codes[char]

    print("\nOriginal Text:", text)
    print("Encoded Text :", encoded_text)


# Main Program
print("HUFFMAN ENCODING USING GREEDY STRATEGY")
print("---------------------------------------")

text = input("Enter the text: ")

if len(text) == 0:
    print("Please enter a valid text.")
else:
    huffman_encoding(text)



# OUPTUT:--
# HUFFMAN ENCODING USING GREEDY STRATEGY
# ---------------------------------------
# Enter the text: aaaaabbbccd

# Character Frequencies:
# a : 5
# b : 3
# c : 2
# d : 1

# Huffman Codes:
# a : 0
# b : 10
# d : 110
# c : 111

# Original Text: aaaaabbbccd
# Encoded Text : 00000101010111111110