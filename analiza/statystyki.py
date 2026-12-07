from collections import Counter

def format_to_list_extra(text):
    char_list = list(text.upper())
    forbidden = ['.', ',', ':', ';', '"', '-', '_', '?', '!', '+']

    for char in char_list:
        if char in forbidden:
            char_list.remove(char)

    return char_list

def letter_len(text):
    char_list = format_to_list_extra(text)
    length = 0
    excluded = [' ', '\n', '\t', '\r']
    for char in char_list:
        if char in excluded:
            continue
        length += 1
    return length