# Huffman Coding - Run Instructions

This document provides brief instructions on how to compile and run the source codes for the Huffman Coding data structure in C++ and Python.

## C++ Implementation
The C++ implementation is divided into a header file for the data structure and algorithms (`include/huffman.h`) and a source file for execution (`src/main.cpp`).

### Requirements
- A C++ compiler such as `g++` (GCC) or MSVC.

### Steps to Run
1. **Open your terminal** and navigate to the root directory (where this file is located).
2. **Compile the code** by running the following command:
   ```bash
   g++ src/main.cpp -I include -o huffman
   ```
3. **Run the executable**:
   - On Windows:
     ```bash
     .\huffman.exe
     ```
   - On Linux/Mac:
     ```bash
     ./huffman
     ```

---

## Python Implementation
The Python implementation is contained entirely within a single script (`huffman.py`).

### Requirements
- Python 3.x installed on your system.

### Steps to Run
1. **Open your terminal** and navigate to the root directory.
2. **Run the script** by executing the following command:
   ```bash
   python huffman.py
   ```
   *(Note: Depending on your Python environment, you may need to use `python3` instead of `python`)*

---

### Expected Output
Both programs will use a default sample text (`"Huffman coding is a data compression algorithm."`). When you run them, they will output:
1. The frequency-based Huffman Codes for each character.
2. The original string.
3. The encoded binary string using the generated Huffman codes.
4. The decoded string (which will match the original string), verifying that the compression and decompression were successful.
