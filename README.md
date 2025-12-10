# Simple File System Simulator

A Python-based simulation of a file system using an N-ary tree data structure. This project demonstrates tree traversal, recursion, and basic file system operations.

## Features

- **Tree Structure**: Directories and files are represented as nodes in a tree.
- **Interactive CLI**: A command-line interface to interact with the file system.
- **Commands**:
  - `mkdir <name>`: Create a new directory.
  - `touch <name>`: Create a new file.
  - `cd <path>`: Change directory (supports `..` for parent and `/` for root).
  - `ls`: List contents of the current directory.
  - `ls -R`: Recursively list all contents starting from the current directory.

## Getting Started

### Prerequisites

- Python 3.x

### Running the Simulator

1. Open your terminal.
2. Navigate to the project directory.
3. Run the script:

   ```bash
   python file_system.py
   ```

## Usage Example

```bash
/ $ mkdir documents
/ $ cd documents
/documents $ touch file.txt
/documents $ ls
file.txt
/documents $ cd ..
/ $ ls -R
.:
documents/

./documents:
file.txt
```

## Concepts Covered

- **N-ary Tree**: Handling nodes with arbitrary numbers of children.
- **Recursion**: Used in the `ls -R` command to traverse the directory tree.
- **Tree Traversal**: navigating up and down the node hierarchy.
