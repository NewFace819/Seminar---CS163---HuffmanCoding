#include <iostream>
#include <string>
#include "../include/huffman.h"

using namespace std;

int main() {
    string text = "Huffman coding is a data compression algorithm.";
    cout << "--- Huffman Coding in C++ ---" << endl;
    buildHuffmanTree(text);
    return 0;
}
