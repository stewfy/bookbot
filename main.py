from stats import get_word_number

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    text = get_book_text("books/frankenstein.txt")
    words = get_word_number(text)
    word_number = len(words)
    print(word_number, "words found in the document")

main()
