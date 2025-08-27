import sys
from stats import count_words, count_characters, get_char_count_analysis

def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(text)} total words")
    print("--------- Character Count -------")
    
    char_counts = count_characters(text)
    char_analysis = get_char_count_analysis(char_counts)
    
    for char_info in char_analysis:
        print(f"{char_info['char']}: {char_info['num']}")
    
    print("============= END ===============")

main()
