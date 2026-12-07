from analiza import wczytywanie
from analiza import statystyki

def main():
    text = wczytywanie.read()
    print(str(statystyki.letter_len(text)))

if __name__ == '__main__':
    main()