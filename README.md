# Custom LRU-Based File Cache Simulator

A Python-based file caching system that uses the **Least Recently Used (LRU)** replacement algorithm to manage frequently accessed files efficiently.

## Project Overview

This project simulates how an LRU cache works by storing recently accessed files in memory. When the cache reaches its maximum capacity, the least recently used file is automatically removed to make space for new files.

The project uses a **Hash Map** and a **Doubly Linked List** to implement efficient cache operations.

## Features

- Read files from the sample files directory.
- Store frequently accessed files in an LRU cache.
- Retrieve cached files without reading them again from disk.
- Automatically evict the least recently used file when the cache is full.
- Write and update files.
- Remove outdated cached content after a file is updated.
- Display the current cache order.
- Track cache hits, misses, evictions, and hit/miss rates.
- Run automated unit tests.

## Technologies Used

- Python
- Data Structures and Algorithms
- Hash Map (Dictionary)
- Doubly Linked List
- Python `unittest` Framework

## Project Structure

```text
LRU-file-cache-simulator/
│
├── src/
│   ├── cache_node.py
│   ├── lru_cache.py
│   ├── file_manager.py
│   └── main.py
│
├── tests/
│   └── test_cache.py
│
├── sample_files/
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   └── file4.txt
│
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Navigate to the `src` directory:

```bash
cd src
```

5. Run the application:

```bash
python main.py
```

## Running Tests

From the project root directory, run:

```bash
python -m unittest discover -s tests -v
```

## LRU Cache Working Principle

The cache follows the Least Recently Used replacement policy:

- Most Recently Used (MRU) items are placed at the front.
- Least Recently Used (LRU) items are placed at the back.
- When the cache exceeds its capacity, the item at the back is removed.

## Key Concepts Demonstrated

- Hash Map for fast cache lookup.
- Doubly Linked List for maintaining usage order.
- LRU eviction strategy.
- File handling in Python.
- Object-oriented programming.
- Unit testing.

## Author

Developed as a Python Data Structures and Algorithms project.