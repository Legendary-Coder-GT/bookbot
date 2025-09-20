from stats import count_words, get_char_count, sort_char_dict
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

num_words = count_words(get_book_text(sys.argv[1]))
char_dict = get_char_count(get_book_text(sys.argv[1]))

print("============ BOOKBOT ============")
print(f"Analyzing book found at {sys.argv[1]}...")
print("----------- Word Count ----------")
print(f"Found {num_words} total words")
print("--------- Character Count -------")
sorted_chars = sort_char_dict(char_dict)
for entry in sorted_chars:
    if entry['letter'].isalpha():
        print(f"{entry['letter']}: {entry['count']}")
print("============= END ===============")
# Output:
# ============ BOOKBOT ============ 