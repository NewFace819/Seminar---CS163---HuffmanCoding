import heapq
from collections import defaultdict

# A Tree node
class Node:
    def __init__(self, ch, freq, left=None, right=None):
        self.ch = ch
        self.freq = freq
        self.left = left
        self.right = right
        self.huff = ''

    # Define comparison operator for the priority queue
    def __lt__(self, nxt):
        return self.freq < nxt.freq

def printNodes(node, val='', huffmanCode=None):
    if huffmanCode is None:
        huffmanCode = {}
        
    newVal = val + str(node.huff)

    # if node is an edge node then display its huffman code
    if(node.left):
        printNodes(node.left, newVal, huffmanCode)
    if(node.right):
        printNodes(node.right, newVal, huffmanCode)

    # leaf node
    if(not node.left and not node.right):
        print(f"{node.ch} -> {newVal}")
        huffmanCode[node.ch] = newVal

    return huffmanCode

def buildHuffmanTree(text):
    # Count frequency of characters
    freq = defaultdict(int)
    for ch in text:
        freq[ch] += 1
        
    # Queue for the nodes
    pq = []
    
    # Create leaf nodes and push to priority queue
    for key, value in freq.items():
        heapq.heappush(pq, Node(key, value))

    while len(pq) > 1:
        # the two nodes with the lowest frequency
        left = heapq.heappop(pq)
        right = heapq.heappop(pq)

        left.huff = '0'
        right.huff = '1'

        # New internal node, character is merged, frequency is sum
        newNode = Node(left.ch + right.ch, left.freq + right.freq, left, right)

        heapq.heappush(pq, newNode)

    root = pq[0]
    
    print("Huffman Codes are :")
    huffmanCode = printNodes(root)
    
    print(f"\nOriginal string was :\n{text}")
    
    encoded_str = ""
    for ch in text:
        encoded_str += huffmanCode[ch]
        
    print(f"\nEncoded string is :\n{encoded_str}")
    
    return root, encoded_str

def decode(root, encoded_str):
    print("\nDecoded string is:")
    curr = root
    decoded_str = ""
    for bit in encoded_str:
        if bit == '0':
            curr = curr.left
        else:
            curr = curr.right
            
        # Leaf node
        if curr.left is None and curr.right is None:
            decoded_str += curr.ch
            curr = root
            
    print(decoded_str)

if __name__ == "__main__":
    text = "Huffman coding is a data compression algorithm."
    print("--- Huffman Coding in Python ---")
    root, encoded_str = buildHuffmanTree(text)
    decode(root, encoded_str)
