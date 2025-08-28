from stats import get_word_number, get_book_text, get_letter_number

def main():
    path = "books/frankenstein.txt"
    text = get_book_text(path)
    words = get_word_number(text)
    word_number = len(words)
    dict = get_letter_number(text)

    print("============ BOOKBOT ============")
    #print("Analyzing book found at", path,"...")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print("Found", word_number, "total words")
    print("--------- Character Count -------")
    for letter, count in dict.items():
        print(f"{letter}: {count}")
    print("============= END ===============")
    

main()
