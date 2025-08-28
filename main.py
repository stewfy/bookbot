from stats import get_word_number, get_book_text, get_letter_number
import sys

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    path = sys.argv[1]

    text = get_book_text(path)
    words = get_word_number(text)
    word_number = len(words)
    dict = get_letter_number(text)

    print("============ BOOKBOT ============")
    print("Analyzing book found at", path,"...")
    print("----------- Word Count ----------")
    print("Found", word_number, "total words")
    print("--------- Character Count -------")
    for letter, count in dict.items():
        print(f"{letter}: {count}")
    print("============= END ===============")
    

main()
