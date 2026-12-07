from collections import Counter
punctuation = ['.', ',', ':', ';', '"', '-', '_', '?', '!', '+', '^', '[', ']', '(', ')']
#digits = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
white_symbols = [' ', '\n', '\t', '\r']

def format_to_list_extra(text):
    char_list = list(text.upper())
    passed_char_list = []

    for char in char_list:
        if char in punctuation:
            continue
        passed_char_list.append(char)
    char_list = passed_char_list

    return char_list

def letter_len(text):
    char_list = format_to_list_extra(text)
    length = 0
    for char in char_list:
        if char in white_symbols:
            continue
        length += 1
    return length

def format_to_word_list(text):
    char_list = format_to_list_extra(text)

    letter_cache = ""
    word_list = []
    for char in char_list:
        if char in white_symbols:
            if len(letter_cache) > 0:
                word_list.append(letter_cache)
                letter_cache = ""
            continue
        letter_cache += char
    if letter_cache != "":
        word_list.append(letter_cache)

    return word_list

def word_count(text):
    word_list = format_to_word_list(text)
    return len(word_list)

def line_count(text):
    char_list = format_to_list_extra(text)

    if len(char_list) == 0:
        return 0

    _line_count = 0
    possible_empty_line = False

    for char in char_list:
        #print(char)
        if char == '\n':
            if not possible_empty_line:
                _line_count += 1
                possible_empty_line = True
            continue
        possible_empty_line = False

    if not char_list[-1] == '\n':
        _line_count += 1

    return _line_count

def unique_word_count(text):
    word_list = format_to_word_list(text)
    return Counter(word_list)