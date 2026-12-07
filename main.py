from analiza import wczytywanie
from analiza import statystyki

def main():
    text = wczytywanie.read("dane/przyklad.txt")
    _string_length = statystyki.letter_len(text)
    _word_count = statystyki.word_count(text)
    _line_count = statystyki.line_count(text)
    _unique_word_count = statystyki.unique_word_count(text)

if __name__ == '__main__':
    main()