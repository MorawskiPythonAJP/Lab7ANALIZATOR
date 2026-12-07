
def full_raport(letter_count, word_count, line_count, word_common, min_length):
    remove_list = []
    for word in word_common:
        if len(word) < min_length:
            remove_list.append(word)
    for word in remove_list:
        del word_common[word]

    print("Raport danego tekstu")
    print("\n")
    print("Liczba znaków: " + str(letter_count))
    print("Liczba słów: " + str(word_count))
    print("Liczba niepustych wierszy: " + str(line_count))
    print("Najczęściej występujące słowa: ")
    for word, count in word_common.most_common(5):
        print("\t" + str(word) + ":" + str(count))