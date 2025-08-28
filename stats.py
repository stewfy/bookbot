
def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def get_word_number(text):
    word = text.split()
    return word

def get_letter_number(text):
    lower_text = text.lower()

    app = {
        "a": lower_text.count("a"), 
        "b": lower_text.count("b"), 
        "c": lower_text.count("c"),
        "d": lower_text.count("d"),
        "e": lower_text.count("e"), 
        "f": lower_text.count("f"),
        "g": lower_text.count("g"),
        "h": lower_text.count("h"),
        "i": lower_text.count("i"),
        "j": lower_text.count("j"),
        "k": lower_text.count("k"),
        "l": lower_text.count("l"),
        "m": lower_text.count("m"),
        "n": lower_text.count("n"),
        "o": lower_text.count("o"),
        "p": lower_text.count("p"),
        "q": lower_text.count("q"),
        "r": lower_text.count("r"),
        "s": lower_text.count("s"),
        "t": lower_text.count("t"),
        "u": lower_text.count("u"),
        "v": lower_text.count("v"),
        "w": lower_text.count("w"),
        "x": lower_text.count("x"), 
        "y": lower_text.count("y"),
        "z": lower_text.count("z"),
        "æ": lower_text.count("æ"),
        "â": lower_text.count("â"),
        "ê": lower_text.count("ê"),
        "ë": lower_text.count("ë"),
        "ô": lower_text.count("ô")
        
    }
    
    
    return app
