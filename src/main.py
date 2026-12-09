from lru_cache import LRUCache
from file_manager import FileManager


# Create cache
cache = LRUCache(3)

# Create file manager
file_manager = FileManager("../sample_files")


def read_file():
    filename = input("Enter filename: ")

    # Check cache first
    content = cache.get(filename)

    if content is not None:
        print("\nCACHE HIT")
        print("File retrieved from cache.")
        print("\nContent:")
        print(content)
        return

    # Cache miss
    print("\nCACHE MISS")
    print("Reading file from disk...")

    content = file_manager.read_file(filename)

    if content is None:
        print("File not found.")
        return

    # Add file to cache
    cache.put(filename, content)

    print("\nFile added to cache.")
    print("\nContent:")
    print(content)


def write_file():
    filename = input("Enter filename: ")
    content = input("Enter file content: ")

    file_manager.write_file(filename, content)

    # Remove old version from cache
    cache.remove(filename)

    print("\nFile written successfully.")


def show_cache():
    print("\nCurrent Cache:")
    cache.display()


def show_statistics():
    stats = cache.get_stats()

    print("\n========== CACHE STATISTICS ==========")
    print("Total Requests  :", stats["total_requests"])
    print("Cache Hits      :", stats["hits"])
    print("Cache Misses    :", stats["misses"])
    print("Evictions       :", stats["evictions"])
    print("Hit Rate        :", str(stats["hit_rate"]) + "%")
    print("Miss Rate       :", str(stats["miss_rate"]) + "%")
    print("=======================================")

def main():
    while True:
        print("\n========================================")
        print("       LRU FILE CACHE SIMULATOR")
        print("========================================")
        print("1. Read File")
        print("2. Write File")
        print("3. Show Cache")
        print("4. Show Statistics")
        print("5. Exit")
        print("========================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            read_file()

        elif choice == "2":
            write_file()

        elif choice == "3":
            show_cache()

        elif choice == "4":
            show_statistics()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()