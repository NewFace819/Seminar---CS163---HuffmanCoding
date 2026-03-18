# Seminar---CS163---HuffmanCoding

This repository contains the source codes for Huffman Coding data structure in both C++ and Python as part of the CS163 Seminar.

## Requirements from Assignment
> 8 | Source codes or libraries for the given data structures in C++ and Python, and a brief instruction how to run them.

## Files
- `include/huffman.h`: Core data structure and algorithms for Huffman Coding in C++
- `src/main.cpp`: Main execution file for the C++ implementation
- `huffman.py`: Implementation of Huffman Coding in Python
- `Instructions.md`: Detailed instructions on how to run both implementations

## How to run the source codes
Please refer to the `Instructions.md` file for detailed steps on how to compile and run the C++ and Python codes.
To compile and run the C++ program, you can use any C++ compiler like `g++` (GCC) or MSVC.

1. **Compile**:
   Open your terminal/command prompt and run:
   ```bash
   g++ src/main.cpp -I include -o huffman
   ```

2. **Run**:
   After successful compilation, run the executable:
   - On Windows:
     ```bash
     .\huffman.exe
     ```
   - On Linux/Mac:
     ```bash
     ./huffman
     ```

### Python (`huffman.py`)
To run the Python program, you need to have Python installed on your system.

1. **Run**:
   Open your terminal/command prompt and run:
   ```bash
   python huffman.py
   ```
   *(Note: Depending on your Python installation, you might need to use `python3` instead of `python`)*

## Brief Description
The programs take a sample string, build the Huffman tree by calculating letter frequencies, and generate the Huffman codes for each character. It then displays the encoded string and decodes it back to verify the correctness of the algorithm.