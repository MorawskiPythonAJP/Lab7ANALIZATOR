from analiza.wczytywanie import read as read_file
from analiza.statystyki import letter_len as letter_count, word_count as word_count, line_count as line_count, unique_word_count as unique_word_count
from analiza.raport import full_raport as raport

def main():
    text = read_file("dane/przyklad.txt")
    if not text == "":
        _string_length = letter_count(text)
        _word_count = word_count(text)
        _line_count = line_count(text)
        _unique_word_count = unique_word_count(text)
        raport(_string_length, _word_count, _line_count, _unique_word_count, 5)

if __name__ == '__main__':
    main()