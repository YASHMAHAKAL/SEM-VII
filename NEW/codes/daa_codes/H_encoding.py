

# Define Node class for the Huffman tree
import heapq

# Create a Huffman Tree node
class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right
    def __lt__(self, other):
        return self.freq < other.freq

# Print Huffman codes
def printCodes(node, code=''):
    if not node.left and not node.right:
        print(f"{node.char} -> {code}")
        return
    if node.left:
        printCodes(node.left, code + '0')
    if node.right:
        printCodes(node.right, code + '1')

# Input
n = int(input("Enter number of characters: "))
chars, freq = [], []
for i in range(n):
    chars.append(input(f"Enter character {i+1}: "))
    freq.append(int(input(f"Enter frequency of {chars[-1]}: ")))

# Build Huffman Tree
heap = [Node(chars[i], freq[i]) for i in range(n)]
heapq.heapify(heap)

while len(heap) > 1:
    left = heapq.heappop(heap)
    right = heapq.heappop(heap)
    newNode = Node('', left.freq + right.freq, left, right)
    heapq.heappush(heap, newNode)

# Display Huffman Codes
print("\nHuffman Codes:")
printCodes(heap[0])

