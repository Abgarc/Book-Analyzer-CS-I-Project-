"""
Concepts We Are Practicing:
- Functions
- Loops and Menu-Driven Programs
- Lists and Data Filtering
- Dictionaries
- Counter (from collections)

Modules and Libraries:
- API Requests (requests)
- Text Processing (re - regular expressions)
"""

"""
Author: Abel Garcia Jr
GitHub Link: https://github.com/Abgarc/Book-Analyzer-CS-I-Project-
Project: Book Analyzer (CS I Project)
Extra credit: I implemented a new feature: if choice == '6', then the new feature will be executed, that being a small program that allows you to search for the frequency of a word.
"""

import os
import requests
import re
from collections import Counter

# -----------------------------
# INITIAL DATA
# -----------------------------

my_library = {
    "moby dick": "https://www.gutenberg.org/files/2701/2701-0.txt",
    "peter pan": "https://gutenberg.net.au/ebooks06/0608721.txt"
    
}

# TODO 3: Read stop words from a file instead; this file "EN-Stopwords" contains thousands stop words(2 points)
STOP_WORDS = set()
stopwords_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "EN-Stopwords.txt")

try:
    with open(stopwords_path, "r", encoding="utf-8") as f:
        for line in f:
            word = line.strip().lower()
            if word:
                STOP_WORDS.add(word)
except FileNotFoundError:
    # Fallback set only if the file is missing
    STOP_WORDS = {
        "the", "and", "to", "of", "in", "i",
        "a", "it", "that", "was"
    }



# -----------------------------
# FETCH BOOK
# -----------------------------
def fetch_book(url):
    """Download text from a URL."""
    # TODO 4: Handle exceptions (network errors, invalid URLs, etc.) (1 point)
    try: 
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e: 
        print(f"Error occurred: {e}")
        return None

# -----------------------------
# CLEAN TEXT
# -----------------------------
def clean_text(raw_text):
    """Lowercase text and remove punctuation."""
    return re.findall(r'\b[a-z]{3,}\b', raw_text.lower())

# -----------------------------
# ANALYZE TEXT
# -----------------------------
def analyze_text(words):
    """Remove stop words and count frequencies."""
    filtered_words = [] 
    for w in words: 
        if w not in STOP_WORDS and len(w) > 2:   #checking len(w)> 2 to remove tiny words((is, to, at))
            filtered_words.append(w)

    return Counter(filtered_words).most_common(10)



# -----------------------------
# VISUALIZATION (BAR CHART)
# -----------------------------
# TODO 5: Implement the following function (2 points)
def plot_results(stats, title):
    """Create a bar chart of word frequencies."""
    print(f"--- Top 10 Words in {title} ---")
    if not stats: 
        return
    max_count = stats[0][1]
    for word, count in stats: 
        bar_len = int((count / max_count) * 40) if max_count > 0 else 0
        print(f"{word:<13})| {'█' * bar_len} ({count})")
     

# -----------------------------
# MENU SYSTEM
# -----------------------------
def main():
    while True:
        print("\n--- LIBRARY MANAGER ---")
        print(f"Current Books: {list(my_library.keys())}")
        print("1. Add New Book")
        print("2. Remove Book")
        print("3. Update Book URL")
        print("4. Analyze a Book")
        print("5. Exit")
        print("6. Search Word Frequency")

        choice = input("\nSelect (1-6): ")

        if choice == '1':
            # Add new books to the dictionary (use this website: https://www.gutenberg.org/browse/scores/top)
            # TODO 1.1: Normalize input by removing extra spaces and ignoring case.
                # (e.g., " The Hobbit " (with space) and "the hobbit" should be treated as the same book.) (1 point)
            name = input("Enter Book Title: ").strip()
            url = input("Enter Gutenberg .txt URL: ").strip()

            # TODO 1.2: Validate that the Book title or URL is not empty (1 point)
            # TODO 1.3: Prevent duplicate book names (1 point)
            if not name or not url:
                print("Error: Book title or URL cannot be empty.")
            elif name.lower() in my_library:
                print(f"Error: '{name}' already exists in the library.")
            else:
                my_library[name.lower()] = url
                print(f"'{name}' added.")
            

        elif choice == '2':
            # Remove books from the dictionary
            name = input("Enter title to remove: ").strip().lower()
            #TODO 2: Handle missing books—check if the title exists before trying to delete it.(2 points)
            if name in my_library: 
                del my_library[name]
                print(f"'{name.title()}' removed.")
            else:
                print("Book not found.")

        elif choice == '3':
            # UPDATE OPERATION
            name_input = input("Enter the book title to update: ").strip().lower()
            target_key = None  # Start with None in case we don't find it

            for k in my_library:
                if k.lower() == name_input:
                    target_key = k
                    break  # We found it, so stop looking

            if target_key:
                print(f"Current URL: {my_library[target_key]}")
                new_url = input("Enter new URL: ").strip()
                if new_url == "":
                    print("Invalid URL. Update cancelled.")
                else:
                    my_library[target_key] = new_url
                    print(f"'{target_key}' updated successfully.")
            else:
                print("Book not found.")

        elif choice == '4':
            name_input = input("Which book to analyze? ").strip().lower()
            
            target_key = None   # Start with None in case we don't find it
            for k in my_library:
                if k.lower() == name_input:
                    target_key = k
                    break      # We found it, so stop looking  

            if target_key:
                url = my_library[target_key]
                print(f"Fetching and analyzing '{target_key}'...")
                raw_text = fetch_book(url)

                if raw_text:
                    words = clean_text(raw_text)
                    stats = analyze_text(words)
                    plot_results(stats, target_key)
            else:
                print("Error: Book not found.")

        elif choice == '5':
            print("Goodbye!")
            break
        elif choice == '6': 
            print(f"Available Books: {list(my_library.keys())}")
            name_input = input("Enter book title to search: ").strip().lower()
            target_key = next((k for k in my_library if k.lower() == name_input), None)

            if target_key:
                search_word = input("Enter word to search for: ").strip().lower()
                if not search_word:
                    print("Error: Search word cannot be empty.")
                else:
                    print(f"Downloading and searching {target_key}...")
                    raw_text = fetch_book(my_library[target_key])
                    if raw_text:
                        words = clean_text(raw_text)
                        count = words.count(search_word)
                        print(f"'{search_word}' appears {count} times in '{target_key.title()}'.")
            else: 
                print("Error: Book not found.")


if __name__ == "__main__":
    main()
